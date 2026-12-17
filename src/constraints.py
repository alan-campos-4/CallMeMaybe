
def is_number_token(text: str) -> bool:
	"""True if text uses only characters a JSON number can contain."""
	number_chars = set("0123456789.eE+-")
	return all(char in number_chars for char in text)


def is_string_token(text: str) -> bool:
    """True if a token may be picked while a JSON string value is open.

    A token carrying the closing quote, like ')",', counts as allowed:
    that is how the model says the value is finished, and only the part
    before the quote is kept. Forbidding them instead would throw away
    the characters sitting in front of the quote.

    Characters below 0x20 are illegal raw inside a JSON string, so a
    token holding one before its quote is never allowed.
    """
    body = text.partition('"')[0]
    return all(ord(char) >= 0x20 for char in body)
