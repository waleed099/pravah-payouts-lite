from payouts.auth.api_keys import hash_key, verify_api_key


def test_valid_key():
    assert verify_api_key("partner-key-123", hash_key("partner-key-123"))


def test_empty_key_rejected():
    assert not verify_api_key("", hash_key(""))
    assert not verify_api_key("   ", hash_key("   "))


def test_wrong_key():
    assert not verify_api_key("guess", hash_key("partner-key-123"))
