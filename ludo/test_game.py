import unittest
from game import LudoGame, STARTING_AREA, HOME

class TestLudoGame(unittest.TestCase):

    def setUp(self):
        self.game = LudoGame()

    def test_pawn_movement(self):
        self.game.set_pawns({'RED': [0, -1, -1, -1], 'GREEN': [-1, -1, -1, -1], 'YELLOW': [-1, -1, -1, -1], 'BLUE': [-1, -1, -1, -1]})
        self.game.move_pawn('RED', 0, 4)
        self.assertEqual(self.game.pawns['RED'][0], 4)

    def test_capture(self):
        self.game.set_pawns({'RED': [14, -1, -1, -1], 'GREEN': [13, -1, -1, -1], 'YELLOW': [-1, -1, -1, -1], 'BLUE': [-1, -1, -1, -1]})
        self.game.move_pawn('GREEN', 0, 1)
        self.assertEqual(self.game.pawns['GREEN'][0], 14)
        self.assertEqual(self.game.pawns['RED'][0], STARTING_AREA)

    def test_home_entry(self):
        self.game.set_pawns({'RED': [49, -1, -1, -1], 'GREEN': [-1, -1, -1, -1], 'YELLOW': [-1, -1, -1, -1], 'BLUE': [-1, -1, -1, -1]})
        self.game.move_pawn('RED', 0, 3)
        self.assertEqual(self.game.pawns['RED'][0], 101)

    def test_win_condition(self):
        self.game.set_pawns({'RED': [HOME, HOME, HOME, 104], 'GREEN': [-1, -1, -1, -1], 'YELLOW': [-1, -1, -1, -1], 'BLUE': [-1, -1, -1, -1]})
        self.game.move_pawn('RED', 3, 1)
        self.assertEqual(self.game.pawns['RED'][3], HOME)
        self.assertEqual(self.game.winner, 'RED')

    def test_self_blocking(self):
        self.game.set_pawns({'RED': [5, 6, -1, -1], 'GREEN': [-1, -1, -1, -1], 'YELLOW': [-1, -1, -1, -1], 'BLUE': [-1, -1, -1, -1]})
        is_valid = self.game.is_move_valid('RED', 0, 1)
        self.assertFalse(is_valid)

if __name__ == '__main__':
    unittest.main()
