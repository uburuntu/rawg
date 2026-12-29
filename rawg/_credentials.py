"""Keep RAWG query credentials out of preloaded responses and diagnostics."""

import json
import re
from urllib.parse import quote, quote_plus, unquote_plus

# aiohttp can normalize an already quoted key (for example, %2F becomes /).
_QUERY_KEY = re.compile(r"""([?&]key=)([^&#\s<>"']+)""", re.IGNORECASE)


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
    def hide_query(match):
        if unquote_plus(match.group(2)).startswith(key):
            return match.group(1) + '[REDACTED]'
        return match.group(0)

    if key and text:
        text = _QUERY_KEY.sub(hide_query, text)
        for value in (quote_plus(key), quote(key, safe=''), key):
            text = text.replace(value, '[REDACTED]')
    return text


def clean_body(body, key, *, error):
    """Remove credentials before exposing either the raw body or its models."""
    if not body:
        return body
    if not error and b'key' not in body.lower() and b'next' not in body and b'previous' not in body:
        return body
    try:
        payload = json.loads(body)
    except ValueError:
        # An HTTP error may be plain text or a non-UTF-8 proxy response.
        if error or b'key=' in body.lower():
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
            if error or name == 'key' or _QUERY_KEY.search(value):
                value = redact(value, key)
        return value

    cleaned = clean(payload)
    if cleaned == payload:
        return body
    return json.dumps(cleaned).encode('utf-8')
