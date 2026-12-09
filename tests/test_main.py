"""Tests for the tightened fridge joke entry.

The suite pins down two things: the counted joke is well formed,
and the near-miss variants that would weaken or break the entry
are rejected by the validator before anything reaches disk.
"""

import os
import sys
import tempfile
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from main import JOKE, validate_joke, write_entry


class CountedJokeTests(unittest.TestCase):
    """The joke that counts for the final must stay intact."""

    def test_final_joke_passes_validation(self):
        self.assertEqual(validate_joke(JOKE), JOKE)

    def test_final_joke_is_short_and_one_sentence(self):
        self.assertLess(len(JOKE), 200)
        self.assertEqual(JOKE.count("."), 1)
        self.assertTrue(JOKE.endswith("."))
        self.assertNotIn("\n", JOKE)

    def test_final_joke_keeps_both_anchors(self):
        self.assertIn("fridge", JOKE.lower())
        self.assertIn("direct reports", JOKE.lower())

    def test_final_joke_has_no_padded_now(self):
        self.assertNotIn(" now ", JOKE.lower())


class RejectedVariantTests(unittest.TestCase):
    """Broken or padded variants must fail validation."""

    def test_old_variant_with_now_is_rejected(self):
        old = (
            "The office fridge has a cleaning rota, a sign-up sheet, "
            "and one container so old it now has direct reports."
        )
        with self.assertRaises(ValueError):
            validate_joke(old)

    def test_lowercase_start_is_rejected(self):
        lowered = JOKE[0].lower() + JOKE[1:]
        with self.assertRaises(ValueError):
            validate_joke(lowered)

    def test_missing_direct_reports_is_rejected(self):
        flat = (
            "The office fridge has a cleaning rota, a sign-up sheet, "
            "and one very old container."
        )
        with self.assertRaises(ValueError):
            validate_joke(flat)

    def test_missing_fridge_is_rejected(self):
        elsewhere = (
            "The office kitchen has a cleaning rota, a sign-up sheet, "
            "and one container so old it has direct reports."
        )
        with self.assertRaises(ValueError):
            validate_joke(elsewhere)

    def test_two_sentences_are_rejected(self):
        doubled = (
            "The office fridge has a cleaning rota. "
            "One container so old it has direct reports."
        )
        with self.assertRaises(ValueError):
            validate_joke(doubled)

    def test_whitespace_only_is_rejected(self):
        with self.assertRaises(ValueError):
            validate_joke("   ")

    def test_question_mark_is_rejected(self):
        asked = (
            "The office fridge has a cleaning rota, a sign-up sheet, "
            "and one container so old it has direct reports?"
        )
        with self.assertRaises(ValueError):
            validate_joke(asked)

    def test_overlong_text_is_rejected(self):
        padded = "The office fridge " + "x" * 200 + " direct reports."
        with self.assertRaises(ValueError):
            validate_joke(padded)


class WriteEntryTests(unittest.TestCase):
    """The entry file must hold exactly the joke plus a newline."""

    def test_write_entry_creates_file_with_joke(self):
        with tempfile.TemporaryDirectory() as tmp:
            target = os.path.join(tmp, "out")
            path = write_entry(JOKE, output_dir=target)
            with open(path, encoding="utf-8") as handle:
                self.assertEqual(handle.read(), JOKE + "\n")

    def test_write_entry_file_is_world_readable(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = write_entry(JOKE, output_dir=tmp)
            mode = os.stat(path).st_mode & 0o777
            self.assertEqual(mode, 0o644)


if __name__ == "__main__":
    unittest.main()
