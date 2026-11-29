"""Collect synthetic incident events from a paginated client.

The service can return an empty intermediate page. Only a None cursor marks
completion; other strings, including the empty string, are opaque valid cursors.
"""


def collect_events(fetch_page):
    """Preserve event order and leave page data unchanged."""
    events = []
    cursor = None
    while True:
        page = fetch_page(cursor)
        items = page["events"]
        events.extend(items)
        cursor = page["next_cursor"]
        if not items or cursor is None:
            break
    return events
