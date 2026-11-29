# Incident event pagination fixture

This is an operator-owned synthetic Python repository workload, not production
Microsoft code or data. It reproduces a plausible client bug: filtered APIs can
return an empty page while more results remain behind a continuation cursor.

Task `incident-pagination-v1`: repair `collect_events` so it visits all pages,
preserves event order, leaves page data unchanged, and terminates only when
`next_cursor` is `None`. Other strings, including `""`, are valid opaque cursors.
Use the standard library only; no network access, credentials or packages.

Run `python -I -S test_incident_events.py` from this directory. The base fixture
intentionally fails the empty-intermediate-page test. Platform CI checks that
reproduction and runs separate operator-owned regression cases in a bounded
validation container. Editing project tests cannot replace those mandatory cases.

A known one-line reference repair exists only to verify the validator. Reference
repair results must be labelled as such, never counted as agent-generated fixes.
An actual agent repair and draft-PR delivery remain separate end-to-end evidence.
