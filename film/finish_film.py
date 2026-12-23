#!/usr/bin/env python3
"""Finish the film or a stepped preview: hold stepped frames, upscale, draw the year clock, passenger count and subtitles, encode, mux sound.

  python3 finish_film.py FRAMES_DIR OUT.mp4 [--step K] [--size 1920x1080] [--audio sound/master.wav] [--no-burn] [--no-counter] [--crf 19] [--tag PREVIEW]
Reads timeline.csv (chapters, clock) and release/cues.json ([[start_s, end_s, "text"], ...]). Writes new-en.srt, en.vtt and
chapters.txt beside OUT. Needs Pillow, NumPy, OpenCV and ffmpeg. With --step K, frame F is shown for frames F..F+K-1.
"""
import argparse, glob, json, os, subprocess as sp, sys
import cv2, numpy as np
from PIL import Image, ImageDraw, ImageFont
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from clock import Ctx
ap = argparse.ArgumentParser(); ap.add_argument('frames'); ap.add_argument('out'); ap.add_argument('--step', type=int, default=1); ap.add_argument('--size', default='1920x1080')
ap.add_argument('--audio'); ap.add_argument('--no-burn', action='store_true'); ap.add_argument('--crf', type=int, default=19); ap.add_argument('--no-counter', action='store_true'); ap.add_argument('--tag', default=''); ap.add_argument('--cues', default=os.path.join(HERE, 'release', 'cues.json'))
A = ap.parse_args(); W, H = map(int, A.size.split('x')); ctx = Ctx(); N, FPS = ctx.N, 24
have = {int(os.path.basename(f)[:-4]): f for f in glob.glob(os.path.join(A.frames, '[0-9]*.png')) if os.path.basename(f)[:-4].isdigit()}
need = list(range(0, N, A.step)); missing = [f for f in need if f not in have]
assert not missing, 'missing frames: %s ...' % missing[:10]
cues = json.load(open(A.cues, encoding='utf-8')) if os.path.exists(A.cues) else []
for a, b, t in cues: assert 0 <= a < b <= N/FPS and len(t.replace('\n', ''))/(b-a) < 19 and t.count('\n') <= 1, ('cue too fast, too long or outside the cut', a, b, t)
for (a, b, t), (c, d, u) in zip(cues, cues[1:]): assert b <= c, ('cues overlap', b, c)
def font(size, bold=False):
    for p in ['/usr/share/fonts/opentype/inter/Inter-%s.otf' % ('SemiBold' if bold else 'Regular'), '/usr/share/fonts/truetype/dejavu/DejaVuSans%s.ttf' % ('-Bold' if bold else '')]:
        if os.path.exists(p): return ImageFont.truetype(p, size)
    raise SystemExit('no sans-serif font found')
k = H/1080; f_sub = font(round(46*k)); f_year = font(round(76*k), True); f_tag = font(round(25*k)); f_small = font(round(22*k))
def stamp(s, sep):
    ms = round(s*1000); return '%02d:%02d:%02d%s%03d' % (ms//3600000, ms//60000 % 60, ms//1000 % 60, sep, ms % 1000)
out = os.path.dirname(os.path.abspath(A.out))
open(os.path.join(out, 'new-en.srt'), 'w', encoding='utf-8').write(''.join('%d\n%s --> %s\n%s\n\n' % (i+1, stamp(a, ','), stamp(b, ','), t) for i, (a, b, t) in enumerate(cues)))
open(os.path.join(out, 'en.vtt'), 'w', encoding='utf-8').write('WEBVTT\n\n'+''.join('%d\n%s --> %s\n%s\n\n' % (i+1, stamp(a, '.'), stamp(b, '.'), t) for i, (a, b, t) in enumerate(cues)))
open(os.path.join(out, 'chapters.txt'), 'w', encoding='utf-8').write(';FFMETADATA1\n'+''.join('[CHAPTER]\nTIMEBASE=1/1000\nSTART=%d\nEND=%d\ntitle=%s\n' % (round(r['a']*1000/FPS), round(r['b']*1000/FPS), r['title']) for r in ctx.rows))
cj = os.path.join(HERE, 'release', 'counter.json'); COUNT = {int(y): t for y, t in json.load(open(cj, encoding='utf-8'))} if os.path.exists(cj) and not A.no_counter else {}
MONTHS = 'JAN FEB MAR APR MAY JUN JUL AUG SEP OCT NOV DEC'.split(); NOW = 2027.0
# the count is drawn only for counted or estimated years that stay on screen for at least 18 frames after the cold open
_n = {}
for _f in range(ctx.rows[0]['b'], N): _n[int(ctx.year(_f))] = _n.get(int(ctx.year(_f)), 0)+1
COUNT = {y: ('over 3.5 million expected in 2026 (estimate)' if y == 2026 else t.replace(' passengers', ' passengers in %d' % y)) for y, t in COUNT.items()
         if _n.get(y, 0) >= 18 and 'no figure' not in t and 'target' not in t and y >= 2004}
def clock_label(f):
    r = ctx.chapter(f); y = ctx.year(f)
    if r is ctx.rows[0] and f < r['b']-ctx.REWIND: return 'TONIGHT', 'DECEMBER 2026'
    if r['id'] == 'c09': return '%s %d' % (MONTHS[min(11, int((y % 1)*12))], int(y)), r['title'].upper()
    return str(int(y)), ('FORECAST  ·  ' if y > NOW else '')+(r['title'].upper() if r is not ctx.rows[0] else 'BACK TO THE BEGINNING')
cmd = ['ffmpeg', '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', '%dx%d' % (W, H), '-framerate', str(FPS), '-i', '-', '-f', 'ffmetadata', '-i', os.path.join(out, 'chapters.txt')]
if A.audio: cmd += ['-i', A.audio]
cmd += ['-map', '0:v', '-map_chapters', '1']+(['-map', '2:a', '-c:a', 'aac', '-b:a', '192k'] if A.audio else [])
cmd += ['-vf', 'scale=out_color_matrix=bt709,format=yuv420p', '-c:v', 'libx264', '-preset', 'medium', '-crf', str(A.crf), '-g', '48', '-colorspace', 'bt709', '-color_trc', 'bt709', '-color_primaries', 'bt709', '-movflags', '+faststart', '-shortest', A.out]
enc = sp.Popen(cmd, stdin=sp.PIPE); base = None; cur = -1
def fade(t, a, b, d=.25): return max(0., min(1., (t-a)/d, (b-t)/d))
for f in range(N):
    src = f-f % A.step
    if src != cur:
        im = cv2.cvtColor(cv2.imread(have[src]), cv2.COLOR_BGR2RGB)
        if im.shape[1] != W: im = cv2.resize(im, (W, H), interpolation=cv2.INTER_LANCZOS4 if im.shape[1]*2 >= W else cv2.INTER_CUBIC)
        base = Image.fromarray(im).convert('RGBA'); cur = src
    lay = Image.new('RGBA', base.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay); t = f/FPS
    big, tag = clock_label(f); R = W-round(84*k)
    d.text((R-d.textlength(big, font=f_year), round(52*k)), big, font=f_year, fill=(255, 247, 232, 255))
    d.text((R-d.textlength(tag, font=f_tag), round(146*k)), tag, font=f_tag, fill=(244, 216, 164, 240))
    cnt = COUNT.get(int(ctx.year(f)), '') if f >= ctx.rows[0]['b'] else ''
    if cnt: d.text((R-d.textlength(cnt, font=f_tag), round(186*k)), cnt, font=f_tag, fill=(255, 255, 255, 205))
    if A.tag: d.text((round(84*k), round(60*k)), A.tag, font=f_small, fill=(255, 255, 255, 150))
    if not A.no_burn:
        for a, b, text in cues:
            al = fade(t, a, b)
            if al <= 0: continue
            lines = text.split('\n'); lh = round(60*k); y0 = H-round(86*k)-lh*len(lines); wmax = max(d.textlength(s, font=f_sub) for s in lines); pad = round(26*k)
            d.rounded_rectangle([W/2-wmax/2-pad, y0-pad*.6, W/2+wmax/2+pad, y0+lh*len(lines)+pad*.35], radius=round(14*k), fill=(8, 14, 22, round(168*al)))
            for j, s in enumerate(lines): d.text((W/2-d.textlength(s, font=f_sub)/2, y0+j*lh), s, font=f_sub, fill=(255, 255, 255, round(255*al)))
    enc.stdin.write(np.asarray(Image.alpha_composite(base, lay).convert('RGB')).tobytes())
enc.stdin.close(); assert enc.wait() == 0
got = sp.check_output(['ffprobe', '-v', 'error', '-select_streams', 'v', '-show_entries', 'stream=nb_frames,width,height', '-of', 'csv=p=0', A.out]).decode().strip()
assert got == '%d,%d,%d' % (W, H, N), got
sp.check_call(['ffmpeg', '-v', 'error', '-xerror', '-i', A.out, '-f', 'null', '-'])
print('%s  %dx%d  %d frames  %.3f s  %d cues  decoded clean' % (os.path.basename(A.out), W, H, N, N/FPS, len(cues)))
