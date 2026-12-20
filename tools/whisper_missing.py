"""Local whisper transcription of the 9 videos that have no downloadable captions (YouTube or FAU.tv).

Downloads the audio if missing (materials/audio/), transcribes it in 20-minute chunks (whole lectures ran out
of memory) and writes materials/transcripts/raw/<name>.whisper.txt ('seconds<TAB>text'), read by transcripts.py.
Every finished chunk is kept in materials/audio/chunks/, so an interrupted run resumes: just start it again.
Run: python -I -X utf8 tools/whisper_missing.py
"""
import time
from pathlib import Path

import av
import numpy as np
import yt_dlp
from faster_whisper import WhisperModel

ROOT = Path(__file__).resolve().parent.parent
RAW = ROOT / 'materials/transcripts/raw'
AUDIO = ROOT / 'materials/audio'
CHUNKS = AUDIO / 'chunks'
PIRSA = ROOT.parent / 'archive-schuller-sources/materials/raw/talks/audio/pirsa-04110037.mp4'
# Schuller's own lectures first, then tutorial 12, the guest lectures 18-19 and the 2004 talk
JOBS = ['022-2XpnbvPy-Zg', '032-xzzSlx4tdOw', '037-nAT1PDkufso', '039-H_1ZBlwVsXo', '040-q9qWR9xUMts',
        '023-iwbJvfFNRh8', '030-sOiifkFYck4', '031-GSxuLzmHyyU', 'pirsa-04110037']
RATE = 16000
CHUNK = 1200 * RATE
PROMPT = 'Physics lecture on general relativity: Schwarzschild, Penrose, Riemann, Christoffel, Lie derivative, Hamiltonian.'


def audio_file(name):
    if name.startswith('pirsa'):
        return PIRSA
    found = [p for p in AUDIO.glob(name + '.*') if p.suffix != '.part']
    if not found:
        opts = {'format': 'bestaudio/best', 'quiet': True, 'noprogress': True, 'no_warnings': True,
                'outtmpl': str(AUDIO / f'{name}.%(ext)s')}
        with yt_dlp.YoutubeDL(opts) as y:
            y.download([f'https://youtu.be/{name[4:]}'])
        found = [p for p in AUDIO.glob(name + '.*') if p.suffix != '.part']
    return found[0]


def decode(path):
    with av.open(str(path)) as c:
        rs = av.AudioResampler(format='s16', layout='mono', rate=RATE)
        out = [f.to_ndarray() for fr in c.decode(audio=0) for f in rs.resample(fr)]
    return np.concatenate(out, axis=1).flatten()


CHUNKS.mkdir(parents=True, exist_ok=True)
model = None
failed = []
for name in JOBS:
    out = RAW / f'{name}.whisper.txt'
    if out.exists():
        continue
    t0 = time.time()
    try:
        pcm = decode(audio_file(name))
        print(time.strftime('%H:%M'), name, f'{len(pcm) / RATE / 60:.0f} min of audio', flush=True)
        model = model or WhisperModel('distil-large-v3', device='cpu', compute_type='int8', cpu_threads=6)
        parts = []
        for k in range(0, len(pcm), CHUNK):
            part = CHUNKS / f'{name}.{k // CHUNK:02d}.txt'
            if not part.exists():
                segs, _ = model.transcribe(pcm[k:k + CHUNK].astype(np.float32) / 32768, language='en',
                                           vad_filter=True, initial_prompt=PROMPT)
                text = ''.join(f'{int(s.start + k / RATE)}\t{s.text.strip()}\n' for s in segs)
                tmp = part.with_suffix('.tmp')
                tmp.write_text(text, encoding='utf-8')
                tmp.replace(part)
                print(time.strftime('%H:%M'), '  chunk', part.name, flush=True)
            parts.append(part.read_text(encoding='utf-8'))
        out.write_text(''.join(parts), encoding='utf-8')
        print(time.strftime('%H:%M'), 'DONE', name, f'{(time.time() - t0) / 60:.0f} min', flush=True)
    except Exception as e:  # one bad file must not stop the others
        failed.append(name)
        print('FAILED', name, repr(e)[:300], flush=True)
print('all done' if not failed else f'failed: {failed}', flush=True)
raise SystemExit(bool(failed))
