"""Runs every program of chapter 41 and writes expected/."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import compiler, images, prescan, states, tasks  # noqa: E401,E402

if __name__ == "__main__":
    for m in (compiler, prescan, states, tasks, images):
        m.main()
