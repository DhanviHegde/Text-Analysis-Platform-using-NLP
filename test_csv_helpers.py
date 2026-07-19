import unittest

from csv_helpers import find_text_column


class FindTextColumnTest(unittest.TestCase):
    def test_prefers_known_text_alias(self):
        self.assertEqual(
            find_text_column(["source", "tweet_text", "created_at"]),
            "tweet_text",
        )

    def test_matches_case_and_surrounding_whitespace(self):
        self.assertEqual(
            find_text_column(["source", " Full_Text "]),
            " Full_Text ",
        )

    def test_uses_first_column_when_no_alias_matches(self):
        self.assertEqual(find_text_column(["body_copy", "source"]), "body_copy")

    def test_accepts_generators(self):
        columns = (column for column in ["id", "review"])

        self.assertEqual(find_text_column(columns), "review")

    def test_returns_none_for_empty_columns(self):
        self.assertIsNone(find_text_column([]))


if __name__ == "__main__":
    unittest.main()
