"""Opt-in real Nginx regression against a synthetic backend on a private network.

JIAYOU_NGINX_TEST_CONTEXT=desktop-linux python -m unittest discover -s deployment/tests
No host ports, application credentials, existing containers or databases are used.
"""
import json
import os
from pathlib import Path
import subprocess
import tempfile
import unittest
import uuid

ROOT = Path(__file__).resolve().parents[2]
CONTEXT = os.environ.get('JIAYOU_NGINX_TEST_CONTEXT')
NGINX = 'nginxinc/nginx-unprivileged:stable-alpine@sha256:f5116ed4606f3eb015dd4a8e28cb9b351476dc0ad4bc6e9f93b19cec130cdf03'


@unittest.skipUnless(CONTEXT, 'Explicit disposable local Docker context required')
class NginxSecurityTest(unittest.TestCase):
    def docker(self, *args):
        result = subprocess.run(['docker', '--context', CONTEXT, *args], text=True,
                                capture_output=True, timeout=120)
        self.assertEqual(result.returncode, 0, result.stderr)
        return result.stdout.strip()

    def test_limits_headers_payload_and_ingress_identity(self):
        endpoint = json.loads(self.docker('context', 'inspect', CONTEXT))[0]['Endpoints']['docker']['Host']
        self.assertTrue(endpoint.startswith(('npipe://', 'unix://')), 'Remote engines are not permitted')
        prefix = 'jiayou-nginx-test-' + uuid.uuid4().hex[:12]
        network = prefix + '-net'
        containers = []
        self.docker('network', 'create', '--internal', network)
        try:
            with tempfile.TemporaryDirectory(prefix=prefix) as temp:
                fixture = Path(temp)
                for role in ('client', 'untrusted'):
                    name = prefix + '-' + role
                    self.docker('run', '-d', '--name', name, '--network', network,
                                'node:24.21.0-alpine', 'node', '-e', 'setInterval(()=>{},10000)')
                    containers.append(name)
                client_ip = json.loads(self.docker('inspect', containers[0]))[0]['NetworkSettings']['Networks'][network]['IPAddress']
                (fixture/'trusted.conf').write_text('''geo $realip_remote_addr $jiayou_trusted_ingress {
    default 0;
    %s/32 1;
}
set_real_ip_from %s;
real_ip_header X-Forwarded-For;
real_ip_recursive off;
map "$jiayou_trusted_ingress:$http_x_forwarded_proto" $jiayou_forwarded_proto {
    default "";
    "1:https" https;
}
''' % (client_ip, client_ip), encoding='utf-8')
                main = (ROOT/'frontend/nginx-main.conf').read_text(encoding='utf-8')
                (fixture/'nginx.conf').write_text(main.replace('/etc/nginx/jiayou/trusted-ingress.conf', '/fixture/trusted.conf').replace('/tmp/jiayou-nginx/*.conf', '/fixture/server.conf'), encoding='utf-8')
                server = (ROOT/'frontend/nginx.conf').read_text(encoding='utf-8').replace('${JIAYOU_PUBLIC_HOST}', 'fixture.invalid')
                (fixture/'server.conf').write_text(server, encoding='utf-8')
                (fixture/'index.html').write_text('synthetic static fixture', encoding='utf-8')
                backend = prefix + '-backend'
                self.docker('run', '-d', '--name', backend, '--network', network, '--network-alias', 'backend',
                            'node:24.21.0-alpine', 'node', '-e',
                            "require('http').createServer((q,s)=>setTimeout(()=>{s.setHeader('Content-Type','application/json');s.end('{}')},q.url.includes('slow')?1000:0)).listen(8080)")
                containers.append(backend)
                frontend = prefix + '-frontend'
                mount = f'type=bind,src={fixture},dst=/fixture,readonly'
                self.docker('run', '-d', '--name', frontend, '--network', network, '--network-alias', 'fixture.invalid',
                            '--mount', mount, '--mount', f'type=bind,src={fixture}/index.html,dst=/usr/share/nginx/html/index.html,readonly',
                            '--entrypoint', 'nginx', NGINX, '-c', '/fixture/nginx.conf', '-g', 'daemon off;')
                containers.append(frontend)
                script = r'''
const assert = require('node:assert/strict');
const delay = ms => new Promise(resolve => setTimeout(resolve,ms));
const get = (path, options={}) => fetch('http://fixture.invalid:8080'+path, {
  ...options, headers:{host:'fixture.invalid','x-forwarded-proto':'https',...options.headers}});
const headers = response => {
  assert.equal(response.headers.get('x-content-type-options'),'nosniff');
  assert.equal(response.headers.get('x-frame-options'),'DENY');
  assert.ok(response.headers.get('content-security-policy'));
  assert.equal(response.headers.get('cache-control'),'no-store');
};
(async()=>{
  for(let i=0;i<30;i++) {try {if((await get('/_jiayou_health')).status===200)break;}catch{} await delay(100);}
  const ok=await get('/api/v1/health'); assert.equal(ok.status,200);headers(ok);
  const large=await get('/api/v1/payload',{method:'POST',body:'x'.repeat(65537)});
  assert.equal(large.status,413);headers(large);
  assert.equal((await large.json()).error,'PAYLOAD_TOO_LARGE');
  const concurrent=await Promise.all(Array.from({length:40},()=>get('/api/v1/slow')));
  assert.ok(concurrent.some(r=>r.status===429));assert.ok(concurrent.some(r=>r.status===200));
  await delay(1500);
  // Each identity is below its own connection limit; the shared budget still caps work.
  const distributed=await Promise.all(Array.from({length:80},(_,i)=>get('/api/v1/slow',{
    headers:{'x-forwarded-for':'198.51.100.'+(1+i%8)}})));
  assert.ok(distributed.some(r=>r.status===429));assert.ok(distributed.some(r=>r.status===200));
  await delay(1500);
  const auth=await Promise.all(Array.from({length:60},()=>get('/api/v1/auth/login',{method:'POST'})));
  const rejected=auth.filter(r=>r.status===429); assert.ok(rejected.length>=30);
  for(const r of rejected){headers(r);assert.equal(r.headers.get('retry-after'),'1');
    assert.equal((await r.json()).error,'RATE_LIMITED');}
  assert.equal((await get('/_jiayou_health')).status,200);
  assert.equal((await get('/')).status,200);
  console.log(JSON.stringify({apiHeaders:true,payload413:true,concurrency429:true,globalConcurrency429:true,auth429:true,
     authRejected:rejected.length,staticAndHealthUnaffected:true}));
})().catch(e=>{console.error(e);process.exit(1)});
'''
                result = json.loads(self.docker('exec', containers[0], 'node', '-e', script))
                self.assertTrue(result['concurrency429'])
                spoof = self.docker('exec', containers[1], 'node', '-e',
                    "fetch('http://fixture.invalid:8080/api/v1/health',{headers:{host:'fixture.invalid','x-forwarded-proto':'https','x-forwarded-for':'" + client_ip + "'}}).then(r=>console.log(r.status))")
                self.assertEqual(spoof, '400', 'Untrusted peers cannot assert HTTPS or client identity')
        finally:
            for name in reversed(containers):
                self.docker('rm', '-f', name)
            self.docker('network', 'rm', network)


if __name__ == '__main__':
    unittest.main()
