"""Where everything lives. YTAUTO_HOME overrides the project root (tests use a temp dir)."""
from __future__ import annotations

import os

ROOT = os.path.abspath(os.environ.get('YTAUTO_HOME') or os.path.join(os.path.dirname(__file__), '..'))


def _d(*p):
    path = os.path.join(ROOT, *p)
    os.makedirs(path, exist_ok=True)
    return path


def channels_dir():
    return _d('config', 'channels')


def secrets_dir():
    """YTAUTO_SECRETS moves secrets out of the project, e.g. ~/.config/ytauto/secrets. Recommended
    when the project is inside a web server's document root."""
    path = os.path.expanduser(os.environ.get('YTAUTO_SECRETS') or '') or os.path.join(ROOT, 'secrets')
    os.makedirs(path, exist_ok=True)
    try:
        os.chmod(path, 0o700)
    except OSError:
        pass
    return path


def data_dir(*p):
    return _d('data', *p)


def work_dir(channel, job_id):
    return _d('data', 'work', channel, job_id)


def assets_dir(*p):
    return os.path.join(ROOT, 'assets', *p)
