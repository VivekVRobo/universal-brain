from universal_brain.api.redaction import redact_evidence_payload


def test_evidence_redaction_handles_camel_case_secret_keys():
    payload = {
        "apiKey": "api-key-value",
        "privateKey": "private-key-value",
        "nested": [{"accessToken": "access-token-value"}],
    }

    redacted = redact_evidence_payload(payload)

    assert redacted["apiKey"] == "[REDACTED]"
    assert redacted["privateKey"] == "[REDACTED]"
    assert redacted["nested"][0]["accessToken"] == "[REDACTED]"
    assert "api-key-value" not in str(redacted)
    assert "private-key-value" not in str(redacted)
    assert "access-token-value" not in str(redacted)
