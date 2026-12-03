"""Local JSON storage: atomic writes and an exclusive lock for read-modify-write."""
from __future__ import annotations

import contextlib
import fcntl
import json
import os
import tempfile


def read_json(path, default=None):
    try:
        with open(path, encoding='utf-8') as f:
            return json.load(f)
    except FileNotFoundError:
        return default


def write_json(path, data, mode=None):
    """Write to a temp file in the same folder, then rename: readers never see half a file."""
    d = os.path.dirname(os.path.abspath(path))
    os.makedirs(d, exist_ok=True)
    fd, tmp = tempfile.mkstemp(prefix='.tmp-', dir=d)
    try:
        with os.fdopen(fd, 'w', encoding='utf-8') as f:
            json.dump(data, f, ensure_ascii=False, indent=2, sort_keys=False)
            f.write('\n')
            f.flush()
            os.fsync(f.fileno())
        if mode is not None:
            os.chmod(tmp, mode)
        os.replace(tmp, path)
    except BaseException:
        with contextlib.suppress(OSError):
            os.unlink(tmp)
        raise


@contextlib.contextmanager
def locked(path, blocking=True):
    """Exclusive advisory lock on <path>.lock. Yields False if non-blocking and already held."""
    os.makedirs(os.path.dirname(os.path.abspath(path)), exist_ok=True)
    f = open(path + '.lock', 'a+')
    try:
        try:
            fcntl.flock(f, fcntl.LOCK_EX | (0 if blocking else fcntl.LOCK_NB))
        except BlockingIOError:
            yield False
            return
        try:
            yield True
        finally:
            fcntl.flock(f, fcntl.LOCK_UN)
    finally:
        f.close()


@contextlib.contextmanager
def update_json(path, default=None, mode=None):
    """with update_json(p, {}) as data: data['x'] = 1   -> saved atomically under a lock."""
    with locked(path):
        data = read_json(path, default if default is not None else {})
        yield data
        write_json(path, data, mode=mode)
