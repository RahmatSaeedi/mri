"""A lock file beside a shared text file, and an atomic write. Used by add_ref.py and add_term.py."""
import contextlib
import os
import time


@contextlib.contextmanager
def lock(path, wait_s=120):
    name, t0 = path + ".lock", time.time()
    while True:
        try:
            os.close(os.open(name, os.O_CREAT | os.O_EXCL))
            break
        except (FileExistsError, PermissionError):
            if time.time() - t0 > wait_s:
                raise SystemExit(f"{name} is held for over {wait_s} s; look who holds it")
            time.sleep(0.2)
    try:
        yield
    finally:
        os.remove(name)


def write(path, text):
    tmp = path + ".tmp"
    with open(tmp, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text)
    os.replace(tmp, path)
