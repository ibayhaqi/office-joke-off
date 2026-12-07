import os
import subprocess
import sys
import tempfile
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
import main


class TestJoke(unittest.TestCase):
    def test_under_200_chars(self):
        self.assertLess(len(main.JOKE), 200)

    def test_single_sentence(self):
        self.assertEqual(main.JOKE.count("."), 1)
        self.assertTrue(main.JOKE.endswith("."))

    def test_validate_rejects_long(self):
        with self.assertRaises(ValueError):
            main.validate("x" * 200 + ".")

    def test_deterministic_output_mode_644(self):
        outputs = []
        for _ in range(2):
            with tempfile.TemporaryDirectory() as tmp:
                env = dict(os.environ, MAKEFUN_OUTPUT_DIR=tmp)
                subprocess.run(
                    [sys.executable, "-P", "-s", "main.py"],
                    check=True,
                    env=env,
                    cwd=os.path.join(os.path.dirname(__file__), ".."),
                )
                path = os.path.join(tmp, "entry.txt")
                self.assertEqual(oct(os.stat(path).st_mode)[-3:], "644")
                outputs.append(open(path, "rb").read())
        self.assertEqual(outputs[0], outputs[1])
        self.assertEqual(outputs[0].decode().strip(), main.JOKE)


if __name__ == "__main__":
    unittest.main()
