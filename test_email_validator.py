import pytest
from email_validator import validate_email


@pytest.mark.parametrize("email", [
    "user@example.com",
    "user.name+tag@sub.domain.org",
    "user123@domain.io",
    "USER@EXAMPLE.COM",
])
def test_valid_emails(email):
    assert validate_email(email) is True


@pytest.mark.parametrize("email", [
    "notanemail",
    "missing@tld",
    "@nodomain.com",
    "spaces @domain.com",
    "",
    None,
    123,
])
def test_invalid_emails(email):
    assert validate_email(email) is False
