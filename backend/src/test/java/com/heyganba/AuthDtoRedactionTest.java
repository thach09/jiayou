package com.heyganba;

import com.fasterxml.jackson.databind.ObjectMapper;
import com.heyganba.dto.auth.*;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.ValueSource;

import java.lang.reflect.Modifier;
import java.util.LinkedHashMap;

import static org.assertj.core.api.Assertions.assertThat;

class AuthDtoRedactionTest {
    @ParameterizedTest
    @ValueSource(classes = {LoginRequest.class, RegisterRequest.class, RefreshTokenRequest.class,
            LogoutRequest.class, AuthResponse.class, ChangePasswordRequest.class,
            TwoFactorSetupResponse.class, TwoFactorCodeRequest.class})
    void diagnosticStringsRedactCredentialsWithoutChangingTheJsonContract(Class<?> type) throws Exception {
        ObjectMapper mapper = new ObjectMapper();
        var values = new LinkedHashMap<String, String>();
        for (var field : type.getDeclaredFields()) {
            if (field.getType() == String.class && !Modifier.isStatic(field.getModifiers())) {
                values.put(field.getName(), "sensitive-fixture-" + field.getName());
            }
        }
        assertThat(values).isNotEmpty();
        Object dto = mapper.readValue(mapper.writeValueAsString(values), type);
        var json = mapper.readTree(mapper.writeValueAsString(dto));
        for (var entry : values.entrySet()) {
            assertThat(dto.toString()).doesNotContain(entry.getValue());
            assertThat(json.get(entry.getKey()).asText()).isEqualTo(entry.getValue());
        }
    }
}
