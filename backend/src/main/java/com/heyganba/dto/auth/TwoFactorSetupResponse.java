package com.heyganba.dto.auth;

import lombok.Builder;

@Builder
public record TwoFactorSetupResponse(
        String secret,
        String otpAuthUrl,
        boolean enabled
) {
    @Override public String toString() {
        return "TwoFactorSetupResponse[credentials=REDACTED]";
    }
}
