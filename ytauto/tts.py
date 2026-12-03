"""Text to speech for the voiceover. Engines:

  none     no voice: each slide stays up for the time it takes to read it (music only, if set)
  espeak   espeak-ng / espeak (offline, robotic): sudo apt install espeak-ng
  gtts     Google Translate voice via the gTTS package (online): pip install gTTS
  command  any program that reads text on stdin and writes an audio file to {out}, e.g. Piper:
             "piper --model /path/en_US-amy-medium.onnx --output_file {out}"
"""
from __future__ import annotations

import os
import shlex
import shutil
import subprocess

from . import media


class TTSError(RuntimeError):
    pass


def reading_seconds(text, speed=1.0):
    return max(2.0, len(text.split()) / 2.5 / (speed or 1.0))


def synth(voice_cfg, text, out_base, language='en'):
    """Write speech for `text`. Returns (audio_path or None, seconds)."""
    engine = voice_cfg.get('engine') or 'none'
    speed = float(voice_cfg.get('speed') or 1.0)
    if engine == 'none':
        return None, reading_seconds(text, speed)
    if engine == 'espeak':
        b = shutil.which('espeak-ng') or shutil.which('espeak')
        if not b:
            raise TTSError('espeak-ng is not installed (sudo apt install espeak-ng)')
        out = out_base + '.wav'
        args = [b, '-s', str(int(165 * speed)), '-w', out]
        if voice_cfg.get('voice') or language:
            args += ['-v', voice_cfg.get('voice') or language]
        p = subprocess.run(args + [text], stdout=subprocess.PIPE, stderr=subprocess.PIPE)
        if p.returncode:
            raise TTSError('espeak failed: %s' % p.stderr.decode('utf-8', 'replace')[-300:])
    elif engine == 'gtts':
        try:
            from gtts import gTTS
        except ImportError:
            raise TTSError('gTTS is not installed (pip install gTTS)')
        out = out_base + '.mp3'
        try:
            gTTS(text=text, lang=voice_cfg.get('voice') or language, tld=voice_cfg.get('accent') or 'com', slow=False).save(out)
        except Exception as e:   # gTTS raises its own error types and network errors
            raise TTSError('gTTS failed: %s' % e)
    elif engine == 'command':
        out = out_base + '.wav'
        cmd = (voice_cfg.get('command') or '').replace('{out}', shlex.quote(out))
        p = subprocess.run(cmd, shell=True, input=text.encode('utf-8'), stdout=subprocess.PIPE, stderr=subprocess.PIPE)
        if p.returncode:
            raise TTSError('voice command failed: %s' % p.stderr.decode('utf-8', 'replace')[-300:])
    else:
        raise TTSError('unknown voice engine %r' % engine)
    if not os.path.exists(out) or not os.path.getsize(out):
        raise TTSError('%s produced no audio' % engine)
    return out, media.duration(out)
