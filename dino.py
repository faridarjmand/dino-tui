#!/usr/bin/env python3
"""A tiny endless desert runner in the terminal."""
import curses
import random
import time
import webbrowser
from dataclasses import dataclass, field

DINO = (
    '     #### ',
    '     #o###',
    '     #####',
    '#   ###   ',
    '######    ',
    '  # #     ',
)
DINO_RUN = DINO[:-1] + ('   # #    ',)
DINO_AIR = DINO[:-1] + ('  ##      ',)
CACTUS = ('  #  ', '# # #', '#####', '  #  ')
PLAYER_X = 7


PROFILE_LINKS = {
    "l": ("LinkedIn", "https://www.linkedin.com/in/faridarjmand/", "linkedin.com/in/faridarjmand"),
    "g": ("GitHub", "https://github.com/faridarjmand", "github.com/faridarjmand"),
    "f": ("Website", "https://farid.wtf/", "farid.wtf"),
}

def open_profile(key):
    if key < 0 or key > 255:
        return False
    info = PROFILE_LINKS.get(chr(key).lower())
    if info is None:
        return False
    try:
        webbrowser.open_new_tab(info[1])
    except (webbrowser.Error, OSError):
        pass  # The visible URL remains available if no browser is configured.
    return True

def profile_lines(cols):
    for key, (_, url, short) in PROFILE_LINKS.items():
        prefix = f"[{key.upper()}] "
        yield prefix + (url if len(prefix + url) < cols else short)


@dataclass
class Obstacle:
    x: float
    sprite: tuple[str, ...] = CACTUS


@dataclass
class Game:
    width: int
    rng: random.Random = field(default_factory=random.Random)
    obstacles: list[Obstacle] = field(default_factory=list)
    elapsed: float = 0.0
    distance: float = 0.0
    altitude: float = 0.0
    velocity: float = 0.0
    next_spawn: float = 0.9
    state: str = 'ready'

    @property
    def score(self):
        return int(self.distance // 5)

    @property
    def speed(self):
        return min(38.0, 15.0 + self.elapsed * 0.65)

    def start(self):
        self.state = 'playing'

    def jump(self):
        if self.state == 'playing' and self.altitude == 0 and self.velocity == 0:
            self.velocity = 25.0

    def collides(self, obstacle):
        # Inset horizontal hitbox keeps forgiving edges around the sprite.
        left, right = PLAYER_X + 1, PLAYER_X + 8
        ox = round(obstacle.x)
        return ox < right and ox + len(obstacle.sprite[0]) > left and round(self.altitude) < len(obstacle.sprite)

    def tick(self, dt):
        if self.state != 'playing':
            return
        self.elapsed += dt
        self.distance += self.speed * dt
        if self.velocity or self.altitude:
            self.altitude += self.velocity * dt
            self.velocity -= 43.0 * dt
            if self.altitude <= 0:
                self.altitude = self.velocity = 0.0
        self.next_spawn -= dt
        if self.next_spawn <= 0:
            self.obstacles.append(Obstacle(self.width - 6))
            self.next_spawn = self.rng.uniform(1.7, 2.8)
        for obstacle in self.obstacles:
            obstacle.x -= self.speed * dt
            if self.collides(obstacle):
                self.state = 'lost'
        self.obstacles = [item for item in self.obstacles if item.x + len(item.sprite[0]) > 0]


def write(win, y, x, text, attr=0):
    rows, cols = win.getmaxyx()
    if y < 0 or y >= rows:
        return
    if x < 0:
        text, x = text[-x:], 0
    if x >= cols:
        return
    try:
        win.addnstr(y, x, text, max(0, cols-x-(y == rows-1)), attr)
    except curses.error:
        pass


def center(win, y, text, attr=0):
    _, cols = win.getmaxyx()
    write(win, y, max(0,(cols-len(text))//2), text, attr)


def sprite(win, y, x, lines, attr):
    for i, line in enumerate(lines):
        for j, char in enumerate(line):
            if char != ' ':
                write(win, y+i, x+j, char, attr)


def main(win):
    try:
        curses.curs_set(0)
    except curses.error:
        pass
    win.keypad(True)
    win.timeout(24)
    green = amber = muted = 0
    if curses.has_colors():
        curses.start_color()
        try:
            curses.use_default_colors()
            bg = -1
        except curses.error:
            bg = curses.COLOR_BLACK
        for pair, fg in enumerate((curses.COLOR_GREEN, curses.COLOR_YELLOW, curses.COLOR_CYAN), 1):
            curses.init_pair(pair, fg, bg)
        green, amber, muted = (curses.color_pair(i) for i in (1,2,3))
    game = None
    best = 0
    paused = False
    last = time.monotonic()
    while True:
        key = win.getch()
        now = time.monotonic()
        dt = min(now-last, 0.06)
        last = now
        rows, cols = win.getmaxyx()
        win.erase()
        if key in (ord('q'), ord('Q'), 27):
            return
        if rows < 23 or cols < 48:
            center(win, rows//2, 'Resize terminal to at least 48 x 23.')
            win.refresh()
            continue
        if game is None or game.width != cols or key in (ord('r'), ord('R')):
            game = Game(cols)
            paused = False
        if open_profile(key) and game.state == 'playing':
            paused = True
        if key in (ord('p'), ord('P')) and game.state == 'playing':
            paused = not paused
        if key in (ord(' '), curses.KEY_UP) and not paused:
            if game.state in ('ready','lost'):
                game = Game(cols)
                game.start()
            else:
                game.jump()
        if not paused:
            game.tick(dt)
        best = max(best, game.score)
        ground = rows - 7
        center(win, 0, f'D I N O   /   SCORE {game.score:05d}   BEST {best:05d}', green | curses.A_BOLD)
        center(win, 2, 'THE TERMINAL DESERT RUNNER', muted | curses.A_DIM)
        write(win, 5, max(3, cols//5), ' .--. ', muted | curses.A_DIM)
        write(win, 6, max(3, cols//5)-2, ' (____) ', muted | curses.A_DIM)
        write(win, 7, max(3, cols*2//3), ' .--. ', muted | curses.A_DIM)
        write(win, 8, max(3, cols*2//3)-2, ' (____) ', muted | curses.A_DIM)
        shift = int(game.distance) % 8
        terrain = ''.join('-' if (i+shift)%8 != 0 else '.' for i in range(cols))
        write(win, ground, 0, terrain, amber)
        for ob in game.obstacles:
            sprite(win, ground-len(ob.sprite), round(ob.x), ob.sprite, amber | curses.A_BOLD)
        body = DINO_AIR if game.altitude else (DINO_RUN if int(game.elapsed*8)%2 else DINO)
        sprite(win, ground-len(body)-round(game.altitude), PLAYER_X, body, green | curses.A_BOLD)
        if game.state == 'ready':
            center(win, rows//2, ' PRESS SPACE TO RUN ', curses.A_REVERSE | curses.A_BOLD)
        elif game.state == 'lost':
            center(win, rows//2, ' GAME OVER  /  SPACE TO RETRY ', curses.A_REVERSE | curses.A_BOLD)
        elif paused:
            center(win, rows//2, ' PAUSED  /  P TO RESUME ', curses.A_REVERSE | curses.A_BOLD)
        center(win, rows-5, 'Space / Up jump    P pause    R restart    Q quit')
        center(win, rows-4, 'Created by Farid Arjmand Manesh', curses.A_DIM)
        for index, line in enumerate(profile_lines(cols)):
            center(win, rows-3+index, line, green | curses.A_UNDERLINE)
        win.refresh()


if __name__ == '__main__':
    curses.wrapper(main)
