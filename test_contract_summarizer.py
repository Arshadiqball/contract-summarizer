import unittest
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
import contract_summarizer as m
class T(unittest.TestCase):
    def test_parse(self):
        got = m.parse("""parties: sample-parties
end: sample-end
payment: sample-payment""")
        self.assertEqual(got["parties"], "sample-parties")
        self.assertEqual(len(got), 3)
    def test_missing(self):
        with self.assertRaises(ValueError):
            m.parse("parties: only")
    def test_blank_value(self):
        with self.assertRaises(ValueError):
            m.parse("parties: ")
