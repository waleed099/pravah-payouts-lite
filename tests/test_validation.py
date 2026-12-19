from payouts.validation import is_missing


def test_none_is_missing():
    assert is_missing(None)


def test_zero_is_not_missing():
    assert not is_missing(0)
