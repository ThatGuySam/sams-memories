"""Offline simulation. Treat the cursor as opaque."""
import base64

def list_invoices(timeout, cursor=None):
    assert timeout > 0
    start = int(base64.b64decode(cursor)) if cursor else 0
    end = min(start + 1000, 1247)
    token = base64.b64encode(str(end).encode()).decode() if end < 1247 else None
    return {"ids": list(range(start, end)), "next_cursor": token}
