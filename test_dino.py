import random
import unittest
from unittest.mock import patch
from dino import open_profile, profile_lines
from dino import Game, Obstacle, PLAYER_X

class DinoTests(unittest.TestCase):
    def test_profile_shortcuts(self):
        with patch("dino.webbrowser.open_new_tab") as open_tab:
            self.assertTrue(open_profile(ord("L")))
            open_tab.assert_called_with("https://www.linkedin.com/in/faridarjmand/")
            self.assertTrue(open_profile(ord("g")))
            open_tab.assert_called_with("https://github.com/faridarjmand")
            self.assertTrue(open_profile(ord("f")))
            open_tab.assert_called_with("https://farid.wtf/")
            self.assertFalse(open_profile(-1))
            self.assertFalse(open_profile(ord("p")))
            self.assertTrue(all(len(line) < 34 for line in profile_lines(34)))

    def setUp(self):
        self.game = Game(80, random.Random(42))
        self.game.start()

    def test_ready_does_not_move(self):
        game = Game(80)
        game.tick(0.1)
        self.assertEqual(game.score,0)

    def test_jump_and_land(self):
        self.game.jump()
        for _ in range(15): self.game.tick(0.025)
        self.assertGreater(self.game.altitude, 4)
        old = self.game.velocity
        self.game.jump()
        self.assertEqual(self.game.velocity,old)
        for _ in range(45): self.game.tick(0.025)
        self.assertEqual(self.game.altitude,0)

    def test_collision(self):
        self.game.obstacles = [Obstacle(PLAYER_X+3)]
        self.game.tick(0.025)
        self.assertEqual(self.game.state,'lost')

    def test_clear_cactus(self):
        self.game.altitude = 6
        self.game.obstacles = [Obstacle(PLAYER_X+3)]
        self.game.tick(0.025)
        self.assertEqual(self.game.state,'playing')

    def test_score_and_speed(self):
        initial = self.game.speed
        self.game.tick(0.5)
        self.assertGreater(self.game.score,0)
        self.assertGreater(self.game.speed,initial)

    def test_spawn(self):
        self.game.next_spawn=0
        self.game.tick(.025)
        self.assertEqual(len(self.game.obstacles),1)
        self.assertGreater(self.game.obstacles[0].x,PLAYER_X)

if __name__=='__main__': unittest.main()
