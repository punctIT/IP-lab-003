import unittest

from snake_game.snake import DOWN, LEFT, RIGHT, UP, Snake


class SnakeTest(unittest.TestCase):
    def test_body_is_built_behind_the_head(self):
        snake = Snake((5, 5), length=3, direction=RIGHT)
        self.assertEqual(snake.body, [(5, 5), (5, 4), (5, 3)])

    def test_move_keeps_the_length(self):
        snake = Snake((5, 5), length=3)
        snake.move()
        self.assertEqual(snake.head, (5, 6))
        self.assertEqual(len(snake.body), 3)

    def test_turn_changes_where_the_head_goes(self):
        snake = Snake((5, 5))
        snake.turn(UP)
        snake.move()
        self.assertEqual(snake.head, (4, 5))

    def test_cannot_reverse_into_itself(self):
        snake = Snake((5, 5), direction=RIGHT)
        snake.turn(LEFT)
        self.assertEqual(snake.direction, RIGHT)

    def test_two_quick_turns_cannot_reverse_the_snake(self):
        # regression: UP then LEFT in the same tick while moving RIGHT
        snake = Snake((5, 5), direction=RIGHT)
        snake.turn(UP)
        snake.turn(LEFT)
        snake.move()
        self.assertEqual(snake.head, (4, 5))
        self.assertFalse(snake.hits_itself())

    def test_turn_back_is_allowed_after_moving(self):
        snake = Snake((5, 5), direction=RIGHT)
        snake.turn(UP)
        snake.move()
        snake.turn(LEFT)
        snake.move()
        self.assertEqual(snake.head, (4, 4))

    def test_grow_adds_one_segment_on_the_next_move(self):
        snake = Snake((5, 5), length=3)
        snake.grow()
        snake.move()
        self.assertEqual(len(snake.body), 4)
        snake.move()
        self.assertEqual(len(snake.body), 4)

    def test_hits_itself_after_a_tight_u_turn(self):
        snake = Snake((5, 5), length=5)
        for direction in (DOWN, LEFT, UP):
            snake.turn(direction)
            snake.move()
        self.assertTrue(snake.hits_itself())

    def test_does_not_hit_itself_when_moving_straight(self):
        snake = Snake((5, 5), length=5)
        for _ in range(3):
            snake.move()
        self.assertFalse(snake.hits_itself())


if __name__ == "__main__":
    unittest.main()
