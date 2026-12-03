import json
import os
import tempfile
from types import SimpleNamespace
from unittest import mock

from tests.helpers import Base, make_channel
from ytauto import channels, metadata, scriptgen

GOOD = {'content_key': 'Octopus Hearts!', 'topic': 'octopus', 'title': 'Octopuses have three hearts',
        'description': 'Why an octopus needs three hearts.', 'tags': ['octopus', 'facts', 'octopus'],
        'thumbnail_text': '3 HEARTS?',
        'segments': [{'on_screen': 'Three hearts?', 'voiceover': 'An octopus has three hearts.'},
                     {'on_screen': 'Blue blood', 'voiceover': 'Its blood is blue.'},
                     {'on_screen': '', 'voiceover': ''}]}


class FakeClient:
    def __init__(self, texts, stop='end_turn'):
        self.texts = list(texts)
        self.calls = []
        self.stop = stop
        self.beta = SimpleNamespace(messages=SimpleNamespace(create=self.create))

    def create(self, **kw):
        self.calls.append(kw)
        return SimpleNamespace(stop_reason=self.stop, content=[SimpleNamespace(type='text', text=self.texts.pop(0))])


class Scripts(Base):
    def test_validate_cleans(self):
        s = scriptgen.validate(json.loads(json.dumps(GOOD)))
        self.assertEqual(s['content_key'], 'octopus-hearts')
        self.assertEqual(len(s['segments']), 2)                 # empty segment dropped

    def test_claude_request_shape(self):
        ch = make_channel('ffx', 'facts')
        fc = FakeClient([json.dumps(GOOD)])
        s = scriptgen.generate(ch, client=fc)
        self.assertEqual(s['title'], GOOD['title'])
        kw = fc.calls[0]
        self.assertEqual(kw['model'], 'claude-opus-5-5')
        self.assertIn('server-side-fallback-2026-07-01', kw['betas'])
        self.assertEqual(kw['extra_body']['fallbacks'], 'default')
        self.assertEqual(kw['extra_body']['output_config']['format']['type'], 'json_schema')
        self.assertNotIn('thinking', kw)                       # Opus 5.5: adaptive by default

    def test_repeat_topic_retried(self):
        ch = make_channel('f2', 'facts')
        other = dict(GOOD, content_key='honey-never-spoils', title='Honey never spoils')
        fc = FakeClient([json.dumps(GOOD), json.dumps(other)])
        s = scriptgen.generate(ch, avoid_keys={'octopus-hearts'}, client=fc)
        self.assertEqual(s['content_key'], 'honey-never-spoils')
        self.assertIn('octopus-hearts', fc.calls[1]['messages'][0]['content'])

    def test_refusal(self):
        ch = make_channel('f3', 'facts')
        with self.assertRaises(scriptgen.ScriptError):
            scriptgen.generate(ch, client=FakeClient(['{}'], stop='refusal'))

    def test_prompt_has_niche_and_kids_safety(self):
        ch = make_channel('kkx', 'kids_education')
        p = scriptgen.build_prompt(ch, avoid_titles=['Old video'])
        self.assertIn('children', p)
        self.assertIn('child-safe', p)
        self.assertIn('Old video', p)


class Metadata(Base):
    def test_generic_shorts(self):
        ch = make_channel('mmx', 'facts', metadata={'description_footer': 'Follow us', 'extra_tags': ['x' * 60] * 20})
        m = metadata.generic(ch, scriptgen.validate(json.loads(json.dumps(GOOD))))
        self.assertTrue(m['title'].endswith('#shorts'))
        self.assertLessEqual(len(m['title']), 100)
        self.assertIn('Follow us', m['description'])
        self.assertLessEqual(len(','.join(m['tags'])), 480)
        self.assertEqual(len(m['tags']), len({t.lower() for t in m['tags']}))

    def test_long_has_no_shorts_tag(self):
        ch = make_channel('llx', 'history', format='long')
        m = metadata.generic(ch, scriptgen.validate(json.loads(json.dumps(GOOD))))
        self.assertNotIn('#shorts', m['title'] + m['description'])

    def test_kidsquiz_matches_original(self):
        ch = make_channel('kq', 'kids_education', renderer='kidsquiz')
        info = {'cat': 'space', 'levelName': 'Class 2', 'code': 'ab12', 'question': 'Which planet is red?',
                'options': ['Mars', 'Venus', 'Earth', 'Jupiter']}
        m = metadata.kidsquiz(ch, info)
        self.assertIn('#shorts', m['title'])
        self.assertNotIn('Mars', m['title'])                    # answer never in the title
        self.assertIn('?s=yt&m=short&p=ab12', m['description'])
        self.assertEqual(channels.load('kq')['metadata']['template'], 'kidsquiz')


class Channels(Base):
    def test_validation(self):
        with self.assertRaises(channels.ChannelError):
            channels.create('Bad Name', 'facts')
        with self.assertRaises(KeyError):
            channels.create('ok', 'cooking')
        with self.assertRaises(channels.ChannelError):
            channels.create('ok2', 'facts', schedule={'timezone': 'Nowhere/X'})
        make_channel('dup', 'facts')
        with self.assertRaises(channels.ChannelError):
            channels.create('dup', 'facts')

    def test_defaults_merge(self):
        ch = make_channel('ddx', 'tech', upload={'privacy': 'unlisted'})
        self.assertEqual(ch['upload']['privacy'], 'unlisted')
        self.assertTrue(ch['upload']['embeddable'])              # default kept
        self.assertEqual(ch.category_id, '28')


class Slides(Base):
    def test_slide_and_thumbnail_images(self):
        from PIL import Image
        from ytauto.renderers import slides
        d = tempfile.mkdtemp()
        p = slides.draw_slide(os.path.join(d, 's.png'), 'A fairly long line of text that has to wrap onto several lines',
                              (1080, 1920), ['#0F172A', '#38BDF8'], 0, 4, watermark='@demo')
        self.assertEqual(Image.open(p).size, (1080, 1920))
        t = slides.make_thumbnail(os.path.join(d, 't.jpg'), 'BIG TEXT', ['#FFFFFF', '#EEEEEE'])
        self.assertEqual(Image.open(t).size, (1280, 720))

    def test_render_calls_ffmpeg(self):
        from ytauto.renderers import slides
        ch = make_channel('rrx', 'facts', video={'music': '/nonexistent.mp3'})
        script = scriptgen.validate(json.loads(json.dumps(GOOD)))
        d = tempfile.mkdtemp()
        calls = []

        def fake_run(args, what='ffmpeg'):
            calls.append((what, args))
            open(args[-1], 'wb').close()   # output file
        with mock.patch('ytauto.media.run', side_effect=fake_run):
            r = slides.render(ch, script, d)
        whats = [w for w, _ in calls]
        self.assertEqual(whats, ['segment 1', 'segment 2', 'join', 'finish'])
        seg_args = calls[0][1]
        self.assertIn('anullsrc=r=48000:cl=stereo', seg_args)    # voice engine none -> silent track
        self.assertIn('libx264', seg_args)
        self.assertTrue(os.path.exists(r['thumbnail']))
        self.assertGreater(r['seconds'], 4)
