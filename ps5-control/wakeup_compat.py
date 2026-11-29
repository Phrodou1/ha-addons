"""Compatibility handling for PS5 Remote Play wake credentials.

pyremoteplay 0.7.x hex-decodes the registration key twice. The second
bytes.fromhex() rejects an otherwise valid *odd-length* hex string.
Interpret that inner hex string as an integer instead, which is equivalent
for valid even-length strings and also supports odd lengths.
"""

import string


def wakeup_credential_from_regist_key(regist_key: str) -> str:
    """Convert a pyremoteplay RegistKey into the decimal DDP wake credential."""
    try:
        inner_hex = bytes.fromhex(regist_key).decode("ascii")
    except (ValueError, UnicodeDecodeError) as exc:
        raise ValueError("Invalid PS5 registration key encoding") from exc

    if not inner_hex or any(char not in string.hexdigits for char in inner_hex):
        raise ValueError("Invalid PS5 registration key content")

    return str(int(inner_hex, 16))
