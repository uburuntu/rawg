"""Keep RAWG query credentials out of preloaded responses and diagnostics."""

import json
from urllib.parse import quote, quote_plus, unquote_plus


def without_key(url):
    """Drop every key parameter without re-encoding other query items."""
    path, fragment_separator, fragment = url.partition('#')
    base, separator, query = path.partition('?')
    if not separator:
        return url
    parts = [
        item for item in query.split('&')
        if unquote_plus(item.partition('=')[0]).lower() != 'key'
    ]
    return base + ('?' + '&'.join(parts) if parts else '') + fragment_separator + fragment


def redact(text, key):
    """Errors may echo a key as plain text or as part of a request URL."""
    if key and text:
        for value in (quote_plus(key), quote(key, safe=''), key):
            text = text.replace(value, '[REDACTED]')
    return text


def clean_body(body, key, *, error):
    """Remove credentials before exposing either the raw body or its models."""
    if not body:
        return body
    if not error and b'next' not in body and b'previous' not in body and b'"key"' not in body:
        return body
    try:
        payload = json.loads(body)
    except ValueError:
        # An HTTP error may be plain text or a non-UTF-8 proxy response.
        if error:
            return redact(body.decode('utf-8', errors='replace'), key).encode('utf-8')
        return body

    def clean(value, name=None):
        if isinstance(value, dict):
            return {k: clean(v, k) for k, v in value.items()}
        if isinstance(value, list):
            return [clean(v) for v in value]
        if isinstance(value, str):
            if name in ('next', 'previous'):
                value = without_key(value)
            if error or name == 'key':
                value = redact(value, key)
        return value

    cleaned = clean(payload)
    if cleaned == payload:
        return body
    return json.dumps(cleaned).encode('utf-8')
