import random
import unittest

from snake_game.food import free_cells, spawn_food


class FoodTest(unittest.TestCase):
    def test_free_cells_skip_the_border_and_occupied_cells(self):
        cells = free_cells(4, 4, occupied=[(1, 1)])
        self.assertEqual(sorted(cells), [(1, 2), (2, 1), (2, 2)])

    def test_food_never_spawns_on_the_snake(self):
        rng = random.Random(0)
        snake = [(1, x) for x in range(1, 9)]
        for _ in range(200):
            self.assertNotIn(spawn_food(4, 10, snake, rng), snake)

    def test_full_board_gives_no_food(self):
        snake = [(y, x) for y in range(1, 3) for x in range(1, 3)]
        self.assertIsNone(spawn_food(4, 4, snake))


if __name__ == "__main__":
    unittest.main()
