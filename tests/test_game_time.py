import unittest
from game_time import GameTime

class TestGameTime(unittest.TestCase):

    def setUp(self):
        self.clock = GameTime()

    def test_starting_time(self):
        self.assertEqual(self.clock.hour, 6)
        self.assertEqual(self.clock.minute, 0)

    def test_advance_time(self):
        self.clock.advance_time(90)
        self.assertEqual(self.clock.hour, 7)
        self.assertEqual(self.clock.minute, 30)

    def test_next_day(self):
        self.clock.advance_time(300)
        self.clock.next_day()
        self.assertEqual(self.clock.day, 2)
        self.assertEqual(self.clock.hour, 6)
        self.assertEqual(self.clock.minute, 0)

if __name__ == "__main__":
    unittest.main()