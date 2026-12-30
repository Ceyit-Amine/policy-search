import unittest
import demo


class Acceptance(unittest.TestCase):
    def test_grounding(self):
        self.assertEqual(demo.recall(), 1)
        for q, key in demo.CASES.items():
            self.assertIn(f"[{key}]", demo.answer(q))
            self.assertIn(demo.DOCS[key], demo.answer(q))
        self.assertEqual(demo.answer("weather"), "No evidence.")
