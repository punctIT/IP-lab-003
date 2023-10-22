import random
import unittest

from snake_game import config
from snake_game.game import Game
from snake_game.snake import UP


def make_game(**kwargs):
    # 10x20 board: the snake starts at (5, 10) heading right
    game = Game(10, 20, rng=random.Random(1), **kwargs)
    game.food = (1, 1)  # out of the way unless a test moves it
    return game


class GameTest(unittest.TestCase):
    def test_new_game(self):
        game = Game(10, 20, rng=random.Random(1))
        self.assertEqual(game.score, 0)
        self.assertFalse(game.over)
        self.assertNotIn(game.food, game.snake.body)

    def test_hitting_a_wall_ends_the_game(self):
        game = make_game()
        game.turn(UP)
        for _ in range(4):
            game.step()
        self.assertFalse(game.over)
        game.step()
        self.assertTrue(game.over)

    def test_wrap_mode_goes_through_walls(self):
        game = make_game(wrap=True)
        game.turn(UP)
        for _ in range(5):
            game.step()
        self.assertFalse(game.over)
        self.assertEqual(game.snake.head, (8, 10))

    def test_eating_food_scores_and_grows_the_snake(self):
        game = make_game()
        game.food = game.snake.next_head()
        game.step()
        self.assertEqual(game.score, config.POINTS_PER_FOOD)
        self.assertEqual(game.eaten, 1)
        game.step()
        self.assertEqual(len(game.snake.body), config.START_LENGTH + 1)

    def test_paused_game_does_not_move(self):
        game = make_game()
        head = game.snake.head
        game.toggle_pause()
        game.step()
        self.assertEqual(game.snake.head, head)
        game.toggle_pause()
        game.step()
        self.assertNotEqual(game.snake.head, head)

    def test_game_speeds_up_every_few_pieces_of_food(self):
        game = make_game(tick_ms=100)
        self.assertEqual((game.level, game.tick_ms), (1, 100))
        game.eaten = config.SPEEDUP_EVERY
        self.assertEqual(game.level, 2)
        self.assertEqual(game.tick_ms, 100 - config.SPEEDUP_MS)

    def test_tick_never_gets_shorter_than_the_minimum(self):
        game = make_game(tick_ms=100)
        game.eaten = 1000
        self.assertEqual(game.tick_ms, config.MIN_TICK_MS)


if __name__ == "__main__":
    unittest.main()
