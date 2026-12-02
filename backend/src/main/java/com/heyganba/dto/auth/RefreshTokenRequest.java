package com.heyganba.dto.auth;

import lombok.AllArgsConstructor;
import lombok.Builder;
import lombok.Data;
import lombok.NoArgsConstructor;

@Data
@lombok.ToString(onlyExplicitlyIncluded = true)
@Builder
@NoArgsConstructor
@AllArgsConstructor
public class RefreshTokenRequest {

    @jakarta.validation.constraints.Size(max=4096)
    private String refreshToken;
}
