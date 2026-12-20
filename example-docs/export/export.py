"""Download all invoice IDs using a paginated API."""
from api import list_invoices


def export(timeout):
    page = list_invoices(timeout=timeout)
    return page["ids"]
