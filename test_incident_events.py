"""Project-visible reproduction; this fixture intentionally has one failing test."""

import runpy
import unittest
from pathlib import Path

collect_events = runpy.run_path(str(Path(__file__).with_name("incident_events.py")))[
    "collect_events"
]


class IncidentEventsTests(unittest.TestCase):
    def collect(self, pages):
        calls = []

        def fetch(cursor):
            calls.append(cursor)
            if len(calls) > 8:
                raise AssertionError("Unexpected repeated pagination")
            return pages[cursor]

        return collect_events(fetch), calls

    def test_single_page(self):
        events, calls = self.collect({None: {"events": [{"id": "first"}], "next_cursor": None}})
        self.assertEqual(events, [{"id": "first"}])
        self.assertEqual(calls, [None])

    def test_multiple_nonempty_pages(self):
        events, calls = self.collect(
            {
                None: {"events": [{"id": "first"}], "next_cursor": "next"},
                "next": {"events": [{"id": "second"}], "next_cursor": None},
            }
        )
        self.assertEqual(events, [{"id": "first"}, {"id": "second"}])
        self.assertEqual(calls, [None, "next"])

    def test_empty_intermediate_page_keeps_following_cursor(self):
        events, calls = self.collect(
            {
                None: {"events": [{"id": "first"}], "next_cursor": "filtered"},
                "filtered": {"events": [], "next_cursor": "last"},
                "last": {"events": [{"id": "last"}], "next_cursor": None},
            }
        )
        self.assertEqual(events, [{"id": "first"}, {"id": "last"}])
        self.assertEqual(calls, [None, "filtered", "last"])

    def test_empty_page_follows_opaque_empty_string_cursor_without_mutation(self):
        pages = {
            None: {"events": [{"id": "first"}], "next_cursor": "filtered"},
            "filtered": {"events": [], "next_cursor": ""},
            "": {"events": [{"id": "last"}], "next_cursor": None},
        }
        original_pages = {
            cursor: {"events": page["events"][:], "next_cursor": page["next_cursor"]}
            for cursor, page in pages.items()
        }

        events, calls = self.collect(pages)

        self.assertEqual(events, [{"id": "first"}, {"id": "last"}])
        self.assertEqual(calls, [None, "filtered", ""])
        self.assertEqual(pages, original_pages)


if __name__ == "__main__":
    unittest.main()
