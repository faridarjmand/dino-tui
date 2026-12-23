import random
import unittest
from dino import Game, Obstacle, PLAYER_X

class DinoTests(unittest.TestCase):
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
