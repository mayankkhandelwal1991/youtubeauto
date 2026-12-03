import os
import shutil
import unittest

from ytauto import channels, paths
from ytauto.store import write_json


def reset():
    for d in ('config', 'secrets', 'data'):
        shutil.rmtree(os.path.join(paths.ROOT, d), ignore_errors=True)


def make_channel(name='demo', niche='facts', signed_in=True, **over):
    ch = channels.create(name, niche, **over)
    write_json(ch.client_path, {'installed': {'client_id': 'cid', 'client_secret': 'cs'}})
    if signed_in:
        write_json(ch.token_path, {'refresh_token': 'rt-' + name, 'channel_id': 'UC' + name, 'channel_title': name.title()})
    return channels.load(name)


class FakeResp:
    def __init__(self, status=200, body=None, headers=None):
        self.status_code = status
        self._body = body
        self.headers = headers or {}
        self.content = b'' if body is None else b'x'
        self.text = str(body)

    def json(self):
        if self._body is None:
            raise ValueError('no body')
        return self._body


class Base(unittest.TestCase):
    def setUp(self):
        reset()
        assert paths.ROOT.startswith('/tmp'), paths.ROOT
