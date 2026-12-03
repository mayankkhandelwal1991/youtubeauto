import datetime as dt
import json
import os
from unittest import mock

from tests.helpers import Base, make_channel
from ytauto import history, inbox, pipeline

GOOD = """Title: Why do cats purr?
Tags: cats, animals, pets
Thumbnail: WHY PURR?
Description:
Cats purr when they are happy.

Watch to the end!
---
Why do cats purr?
Cats purr when they are happy,
and sometimes when they are hurt.

It may help them heal
Purring vibrates at a low frequency.

Follow for more!
"""

UTC = dt.timezone.utc
NOW = dt.datetime(2026, 12, 2, 12, 35, tzinfo=UTC)   # 18:05 IST
SCHED = {'timezone': 'Asia/Kolkata', 'slots': [{'days': 'daily', 'time': '18:00'}], 'max_attempts': 2}


def fake_render(ch, script, workdir):
    v = os.path.join(workdir, 'video.mp4')
    open(v, 'wb').write(b'v')
    return {'video': v, 'thumbnail': None, 'seconds': 10}


class Inbox(Base):
    def setUp(self):
        super().setUp()
        self.ch = make_channel('own', 'facts', script={'provider': 'folder'}, schedule=SCHED)
        self.dir = inbox.folder(self.ch)

    def put(self, name, text):
        with open(os.path.join(self.dir, name), 'w') as f:
            f.write(text)

    def test_parse_text(self):
        s = inbox.parse_text(GOOD)
        self.assertEqual(s['title'], 'Why do cats purr?')
        self.assertEqual(s['tags'], ['cats', 'animals', 'pets'])
        self.assertEqual(s['description'], 'Cats purr when they are happy.\n\nWatch to the end!')
        self.assertEqual(len(s['segments']), 3)
        self.assertEqual(s['segments'][0]['voiceover'], 'Cats purr when they are happy, and sometimes when they are hurt.')
        self.assertEqual(s['segments'][2], {'on_screen': 'Follow for more!', 'voiceover': 'Follow for more!'})

    def test_errors(self):
        with self.assertRaises(inbox.ScriptFileError):
            inbox.parse_text('Title: x\nno separator')
        with self.assertRaises(inbox.ScriptFileError):
            inbox.parse_text('Tags: a\n---\none\n\ntwo')            # no title
        with self.assertRaises(inbox.ScriptFileError):
            inbox.parse_text('Title: x\n---\nonly one slide')

    def test_order_consume_and_json(self):
        self.put('002-b.txt', GOOD.replace('cats purr', 'dogs bark'))
        self.put('001-a.json', json.dumps({'title': 'JSON one', 'segments': [{'on_screen': 'a', 'voiceover': 'a'},
                                                                            {'on_screen': 'b', 'voiceover': 'b'}]}))
        self.put('notes.docx', 'ignored')
        self.assertEqual(inbox.take(self.ch, consume=False)['title'], 'JSON one')   # preview: stays
        self.assertEqual(len(inbox.pending(self.ch)), 2)
        self.assertEqual(inbox.take(self.ch)['source_file'], '001-a.json')
        self.assertEqual(inbox.take(self.ch)['title'], 'Why do dogs bark?')
        self.assertEqual(sorted(os.listdir(os.path.join(self.dir, 'used'))), ['001-a.json', '002-b.txt'])
        with self.assertRaises(inbox.InboxEmpty):
            inbox.take(self.ch)

    def test_broken_file_set_aside(self):
        self.put('001-broken.txt', 'Title: oops\n---\nonly one')
        self.put('002-good.txt', GOOD)
        self.assertEqual(inbox.take(self.ch)['title'], 'Why do cats purr?')
        self.assertEqual(os.listdir(os.path.join(self.dir, 'rejected')), ['001-broken.txt'])

    @mock.patch('ytauto.renderers.slides.render', side_effect=fake_render)
    @mock.patch('ytauto.publisher.upload', return_value={'id': 'V', 'link': 'L', 'privacy': 'public', 'publishAt': ''})
    def test_scheduled_post_uses_inbox(self, upload, render):
        r = pipeline.run_due([self.ch], now=NOW)
        self.assertEqual(r[0][2], 'waiting for scripts')                       # empty: waits, no attempt used
        self.assertEqual(history.slot('own', '2026-12-02T18:00')['attempts'], 0)
        self.put('001.txt', GOOD)
        r = pipeline.run_due([self.ch], now=NOW + dt.timedelta(minutes=10))
        self.assertTrue(r[0][2].startswith('done'))
        self.assertEqual(upload.call_args[0][2]['title'], 'Why do cats purr? #shorts')
        self.assertEqual(inbox.pending(self.ch), [])

    @mock.patch('ytauto.renderers.slides.render', side_effect=fake_render)
    def test_make_does_not_consume(self, render):
        self.put('001.txt', GOOD)
        pipeline.run(self.ch, upload=False)
        self.assertEqual(len(inbox.pending(self.ch)), 1)
