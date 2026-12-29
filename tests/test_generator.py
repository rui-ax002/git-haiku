import unittest
from git_haiku.generator import count_syllables, generate_haiku

class TestGitHaiku(unittest.TestCase):
    def test_count_syllables(self):
        self.assertEqual(count_syllables("git"), 1)
        self.assertEqual(count_syllables("commit"), 2)
        self.assertEqual(count_syllables("repository"), 4)

    def test_generate_haiku_structure(self):
        haiku = generate_haiku("fix bug in login")
        self.assertEqual(len(haiku), 3)
        for line in haiku:
            self.assertIsInstance(line, str)
            self.assertTrue(len(line) > 0)

if __name__ == "__main__":
    unittest.main()
