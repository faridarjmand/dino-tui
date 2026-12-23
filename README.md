<div align="center">

# 🦖 Dino TUI

**The internet is optional. The desert is endless.**

A Chrome Dino-inspired endless runner, reinvented for the terminal with Python and curses.

![Python 3.10+](https://img.shields.io/badge/Python-3.10%2B-3776AB?logo=python&logoColor=white)
![Interface](https://img.shields.io/badge/UI-curses-20a65a)
![Dependencies](https://img.shields.io/badge/dependencies-zero-20a65a)

![Dino TUI gameplay](docs/gameplay.svg)

*Live gameplay captured in an 80 × 24 terminal.*

</div>

## Features

- Retro ASCII dinosaur, drifting desert terrain, and cacti.
- Jump physics and collision detection with increasingly fast gameplay.
- Endless distance-based score and session best.
- Responsive screen, pause/resume, instant restart, and keyboard controls.
- Pure Python, no extra packages on macOS and Linux.

## Quick start

Requires Python 3.10+ and a terminal at least 48 columns × 23 rows.

```bash
git clone https://github.com/faridarjmand/dino-tui.git ~/dino-tui
cd ~/dino-tui
python3 dino.py
```

On Windows, run inside WSL or install `windows-curses` and use `python dino.py`.

## Run from anywhere

Add this alias to your shell configuration, adjusting the path if you cloned elsewhere:

```bash
alias dino='python3 "$HOME/dino-tui/dino.py"'
```

- **Bash:** add it to `~/.bashrc`, then `source ~/.bashrc`.
- **Zsh:** add it to `~/.zshrc`, then `source ~/.zshrc`.

On macOS Bash login shells, use `~/.bash_profile` or ensure it sources `~/.bashrc`. If your project is in `~/project/dino-tui`, use `$HOME/project/dino-tui/dino.py` instead.

Then from any directory:

```bash
dino
```

## Controls

| Key | Action |
| --- | --- |
| `Space` / `↑` | Start, jump, or retry |
| `P` | Pause / resume |
| `R` | Reset round |
| `L` / `G` / `F` | Open LinkedIn / GitHub / website (pauses gameplay) |
| `Q` / `Esc` | Quit |

Watch for incoming cacti, jump over them, and keep running as the desert gets faster. Your session best survives retries and terminal resizing; resizing begins a new round.

## Development

```bash
python3 -m unittest -v
```

See the [development guide](docs/DEVELOPMENT.md) and [changelog](CHANGELOG.md).

Enjoy the nostalgia? A star is always appreciated. ⭐

Made independently. Not affiliated with Google or Chrome.

## Creator

**Farid Arjmand Manesh** · DevOps, SRE & Platform Engineering

[Website](https://farid.wtf/) · [Interactive portfolio](https://faridarjmand.github.io/) · [LinkedIn](https://www.linkedin.com/in/faridarjmand/) · [GitHub](https://github.com/faridarjmand)
