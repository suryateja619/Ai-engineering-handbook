import unittest
from next_token import greedy_decode

class GreedyDecodingTests(unittest.TestCase):
    def test_highest_probability(self):
        self.assertEqual(greedy_decode({"bug": .52, "issue": .25}), "bug")

    def test_empty_input(self):
        with self.assertRaises(ValueError):
            greedy_decode({})

if __name__ == "__main__":
    unittest.main()
