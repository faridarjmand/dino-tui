# Development guide

- `dino.py`: game engine, ASCII sprite renderer, and curses event loop.
- `test_dino.py`: unit tests of the game engine.
- `docs/gameplay.svg`: actual captured gameplay frame for the README.

`Game` tracks player altitude, velocity, score, elapsed time, and moving obstacles. A monotonic timer drives the game loop, and a capped delta limits very large time steps. Jumping uses a vertical velocity and gravity. Collision detection uses a forgiving inset hitbox. The terminal layer renders ASCII sprites and handles input independently of the game rules.

Run `python3 -m unittest -v` to test starting, jumping, landing, collision, obstacle generation, scoring, and acceleration. Run `python3 dino.py` to test terminal rendering, controls, resizing, and restarting.
