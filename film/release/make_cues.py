#!/usr/bin/env python3
"""Cluj airport film: build the subtitle files from the film's one clock.

  python3 make_cues.py            # validate, write, print the cue table
  python3 make_cues.py --quiet    # validate and write only

Reads   ../timeline.csv   chapters as [first_frame, exclusive) at 24 fps (only id, title and the two frame columns set the times)
        cues_src.json     [[chapter_id, offset_seconds_from_chapter_start, duration_seconds, "text"], ...]
Writes  cues.json         [[start_s, end_s, "text"], ...]   (the format ../finish_film.py reads)
        new-en.srt, en.vtt                                  (same cues, numbered)
        timeline.csv, chapters.txt                          (id,title,first_frame,exclusive and FFmetadata, for check_cut.py)
        Caption-check.txt                                   (the table printed below)
No cue time is typed by hand: every start is first_frame / 24 + offset. Change ../timeline.csv and run this again.
The year on the clock at each cue comes from ../clock.py (the film's own clock, which also reads the via column). It is used
for the forecast rule and for the table, never for timing. ../screen_times.md, when present, is read to list which cue is on
screen at each dated event. Any broken rule stops the build with every failure listed. Python standard library only.
"""
import csv, importlib.util, json, os, re, sys
sys.dont_write_bytecode = True      # reading ../clock.py must not write a cache file outside this folder

HERE = os.path.dirname(os.path.abspath(__file__))
FPS = 24
NOW = 2026.96               # December 2026. Anything the clock shows after this is a forecast
HOOK = "What do you do when there's a river parked on your runway?"
MAX_CPS, MAX_LINE, MAX_LINES, MIN_GAP = 19.0, 43, 2, 0.25
MIN_CUES, MAX_CUES, CLEAR_TAIL, MIN_DUR, MAX_DUR = 26, 36, 6.0, 2.0, 7.0

# a line must not end on one of these (articles, prepositions, conjunctions, possessives, "to be" left hanging)
NO_BREAK_AFTER = set('''a an the of in on at to for from by with into onto over under past about near beside towards toward
    through across between among around behind beyond before after since until as than per via and or but nor so its their
    his her our your is are was were be been'''.split())
# operator, airline, builder and maker names that must stay off the screen (brief: no operator or company names)
NAMES = '''wizz tarom lufthansa ryanair lares tars snna malert aeroflot hisky animawings farman goliath junkers douglas
    lockheed fokker avia breguet potez antonov boeing airbus napoca icco socot tehnodomus azimut aquaprociv uti bog'art
    infraser romatsa'''.split() + ['dan air', 'blue air', 'geo arc', 'ground studio', 'aci cluj', 'popp']
HYPE = '''record biggest largest longest busiest greatest best most fastest finest massive huge giant epic amazing incredible
    stunning spectacular iconic legendary unbelievable insane world-class state-of-the-art historic breathtaking'''.split()
ATTACKERS = 'romanian soviet american german hungarian allied luftwaffe russian british usaaf raf'.split()
# figures the research gives as estimates or as officials' round numbers: the cue must say "about" or "estimate"
ESTIMATED = ['180 m', '160 m', '80%', '32,000', '18 m', 'half done', 'three years', '1,400', '3.5 million', '1.4 km', '3 km']
# chapters whose picture is partly illustrative: one cue there must say so
MUST_LABEL = {'c02': 'pre-war hangars', 'c03': 'the 1939 building', 'c04': 'who bombed the field, and the ruins',
              'c09': 'order of assembly of the arcade', 'c10': 'route of the unbuilt part of the channel'}
LABEL_WORDS = ('illustrative', 'imagined', 'estimate')


def load_timeline(path):
    rows = []
    with open(path, encoding='utf-8-sig', newline='') as f:
        for r in csv.DictReader(f):                                  # extra columns (year_from, year_to, via) are not used for timing
            rows.append(dict(id=r['id'].strip(), title=r['title'].strip(), a=int(r['first_frame']), b=int(r['exclusive']),
                             y0=float(r.get('year_from') or 0), y1=float(r.get('year_to') or 0)))
    end = 0
    for r in rows:
        assert r['a'] == end and r['a'] < r['b'], 'timeline.csv: %s expected frame %d, got [%d, %d)' % (r['id'], end, r['a'], r['b'])
        end = r['b']
    assert len({r['id'] for r in rows}) == len(rows), 'timeline.csv: repeated chapter id'
    return rows


def film_clock(rows):
    """year(t seconds) from ../clock.py. Without that file: a straight line through each chapter, and a warning."""
    p = os.path.join(HERE, '..', 'clock.py')
    if os.path.exists(p):
        spec = importlib.util.spec_from_file_location('film_clock', p); m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
        ctx = m.Ctx(os.path.join(HERE, '..', 'timeline.csv'))
        return (lambda t: ctx.year(min(ctx.N-1, max(0., t*FPS)))), '../clock.py'
    def year(t):
        f = t*FPS; r = next((q for q in rows if q['a'] <= f < q['b']), rows[-1])
        return r['y0']+(r['y1']-r['y0'])*(f-r['a'])/(r['b']-r['a'])
    return year, 'a straight line per chapter (../clock.py not found: years in the table are approximate)'


def screen_events(by_id):
    """[(chapter, seconds into chapter, year, event)] from ../screen_times.md, or []."""
    p = os.path.join(HERE, '..', 'screen_times.md'); out = []
    if os.path.exists(p):
        for ln in open(p, encoding='utf-8'):
            c = [x.strip() for x in ln.strip().strip('|').split('|')]
            if len(c) == 6 and c[2] in by_id and re.fullmatch(r'[\d.]+', c[3]): out.append((c[2], float(c[3]), c[4], c[5]))
    return out


def stamp(s, sep):
    ms = round(s*1000); return '%02d:%02d:%02d%s%03d' % (ms//3600000, ms//60000 % 60, ms//1000 % 60, sep, ms % 1000)


def mmss(s):
    s = int(round(s)); return '%02d:%02d' % (s//60, s % 60)


def has_word(text, word):
    return re.search(r'(?<![A-Za-z])'+re.escape(word)+r'(?![A-Za-z])', text, re.I) is not None


def main():
    quiet = '--quiet' in sys.argv
    rows = load_timeline(os.path.join(HERE, '..', 'timeline.csv'))
    by_id = {r['id']: r for r in rows}; total = rows[-1]['b']/FPS
    year_at, clock_from = film_clock(rows)
    src = json.load(open(os.path.join(HERE, 'cues_src.json'), encoding='utf-8'))
    bad, cues, table = [], [], []

    def fail(i, msg):
        bad.append('cue %d: %s' % (i, msg))

    for i, item in enumerate(src, 1):
        if not (isinstance(item, list) and len(item) == 4):
            fail(i, 'needs [chapter_id, offset, duration, text]'); continue
        cid, off, dur, text = item
        if cid not in by_id:
            fail(i, 'unknown chapter %r' % cid); continue
        r = by_id[cid]; c0, c1 = r['a']/FPS, r['b']/FPS
        a = round(c0+off, 3); b = round(a+dur, 3)
        flat = text.replace('\n', ' '); lines = text.split('\n'); low = flat.lower()
        cps = len(flat)/dur if dur > 0 else 999
        # ---- timing
        if off < 0 or dur <= 0: fail(i, 'offset and duration must be positive')
        if b > c1+1e-9: fail(i, 'crosses the end of %s by %.3f s' % (cid, b-c1))
        if not MIN_DUR <= dur <= MAX_DUR: fail(i, 'lasts %.2f s, outside %.1f to %.1f s' % (dur, MIN_DUR, MAX_DUR))
        if cues and cues[-1][1]+MIN_GAP > a+1e-9: fail(i, 'starts %.3f s after the cue before it; needs %.2f s' % (a-cues[-1][1], MIN_GAP))
        # ---- reading speed and shape
        if cps >= MAX_CPS: fail(i, '%.1f characters per second (limit: under %g)' % (cps, MAX_CPS))
        if len(lines) > MAX_LINES: fail(i, '%d lines' % len(lines))
        for ln in lines:
            if len(ln) > MAX_LINE: fail(i, 'line of %d characters: %r' % (len(ln), ln))
            if ln != ln.strip() or not ln or '  ' in ln: fail(i, 'empty line or stray spaces: %r' % ln)
        if len(lines) == 2 and lines[0].strip():
            last = re.sub(r"[^\w']", '', lines[0].split()[-1]).lower()
            if lines[0][-1] not in '.,:;?!' and last in NO_BREAK_AFTER: fail(i, 'line breaks after %r' % last)
        if len(lines) == 1 and len(flat) > MAX_LINE: fail(i, 'one line of %d characters needs a break' % len(flat))
        if flat[-1:] not in ('.', '?', '!'): fail(i, 'is not a finished sentence')
        # ---- content
        for n in NAMES:
            if has_word(flat, n): fail(i, 'names an operator, maker or company: %r' % n)
        for h in HYPE:
            if has_word(flat, h): fail(i, 'superlative or hype word: %r' % h)
        if 'bomb' in low:
            for w in ATTACKERS:
                if has_word(flat, w): fail(i, 'must not say who bombed the airfield (%r)' % w)
        for fig in ('2,100', '2,090', '2,190', '3,500', '3,420', '2100', '2040', '3400'):
            if fig in flat: fail(i, 'figure %r: use "2,040 m" for the present runway and "planned 3,400 m" for the target' % fig)
        if '3,400' in flat and 'planned 3,400 m' not in flat: fail(i, 'write the target as "planned 3,400 m"')
        if '2,040' in flat and '2,040 m' not in flat: fail(i, 'write the present runway as "2,040 m"')
        for fig in ESTIMATED:
            if fig in low and not (has_word(flat, 'about') or has_word(flat, 'estimate')): fail(i, 'estimate %r needs "about" or "Estimate"' % fig)
        y_a, y_b = year_at(a), year_at(b-1e-6)
        future = (r is not rows[0] and y_b > NOW) or any(int(y) >= 2027 for y in re.findall(r'(?<![\d,.])(20[2-9]\d)(?![\d,])', flat))
        if future and not (has_word(flat, 'forecast') or has_word(flat, 'planned')):
            fail(i, 'is on screen after December 2026 (clock %.2f) or names a later year, without "Forecast" or "Planned"' % y_b)
        cues.append([a, b, text])
        table.append((i, cid, a, b, y_a, y_b, cps, text))

    # ---- whole-film rules
    if cues:
        first = cues[0]
        if first[0] > 2.0: bad.append('the first cue starts at %.2f s; it must start within 2 s' % first[0])
        if first[2].replace('\n', ' ') != HOOK: bad.append('the first cue must be the hook question, whole: %r' % HOOK)
        if cues[-1][1] > total-CLEAR_TAIL+1e-9: bad.append('the last cue ends at %.2f s; the final %g s must be clear' % (cues[-1][1], CLEAR_TAIL))
    if not MIN_CUES <= len(cues) <= MAX_CUES: bad.append('%d cues; the film takes %d to %d' % (len(cues), MIN_CUES, MAX_CUES))
    for cid, what in MUST_LABEL.items():
        if not any(row[1] == cid and any(w in row[7].lower() for w in LABEL_WORDS) for row in table):
            bad.append('%s: no cue says that the picture is illustrative (%s)' % (cid, what))
    if not any('not settled' in row[7] for row in table if row[1] == 'c04'): bad.append('c04: say that who bombed the field is not settled')
    # ---- the checks ../finish_film.py makes when it loads cues.json
    for a, b, t in cues:
        if not (0 <= a < b <= total and len(t.replace('\n', ''))/(b-a) < 19 and t.count('\n') <= 1): bad.append('finish_film.py would reject %r' % t)
    for (a, b, t), (c, d, u) in zip(cues, cues[1:]):
        if b > c: bad.append('cues overlap at %.3f s' % c)
    # ---- the release texts must carry the same chapter times
    for name, want in (('YouTube.txt', ['%s %s' % (mmss(r['a']/FPS), r['title']) for r in rows]),
                       ('Field-Guide.md', ['%s to %s' % (mmss(r['a']/FPS)[1:], mmss(r['b']/FPS)[1:]) for r in rows])):
        p = os.path.join(HERE, name)
        if os.path.exists(p):
            body = open(p, encoding='utf-8').read()
            for w in want:
                if w not in body: bad.append('%s lacks the chapter time %r from timeline.csv' % (name, w))
    if bad:
        raise SystemExit('make_cues.py: %d failure(s)\n  ' % len(bad)+'\n  '.join(bad))

    # ---- write
    def put(name, body):
        with open(os.path.join(HERE, name), 'w', encoding='utf-8', newline='\n') as f: f.write(body)
    put('cues.json', '[\n'+',\n'.join(' '+json.dumps(c, ensure_ascii=False) for c in cues)+'\n]\n')
    put('new-en.srt', ''.join('%d\n%s --> %s\n%s\n\n' % (i+1, stamp(a, ','), stamp(b, ','), t) for i, (a, b, t) in enumerate(cues)))
    put('en.vtt', 'WEBVTT\n\n'+''.join('%d\n%s --> %s\n%s\n\n' % (i+1, stamp(a, '.'), stamp(b, '.'), t) for i, (a, b, t) in enumerate(cues)))
    put('timeline.csv', 'id,title,first_frame,exclusive\n'+''.join('%s,%s,%d,%d\n' % (r['id'], r['title'], r['a'], r['b']) for r in rows))
    put('chapters.txt', ';FFMETADATA1\n'+''.join('[CHAPTER]\nTIMEBASE=1/1000\nSTART=%d\nEND=%d\ntitle=%s\n' % (
        round(r['a']*1000/FPS), round(r['b']*1000/FPS), r['title']) for r in rows))
    shown = sum(b-a for a, b, _ in cues)
    out = ['Cluj airport film: caption check. Written by make_cues.py from ../timeline.csv and cues_src.json.',
           'Subtitles are a timed reading of the on-screen text. The film has no narration.',
           'Clock years from %s.' % clock_from, '',
           '%d cues, %.1f s of text in %.0f s of film (%.0f%%). Fastest cue %.1f characters per second; limit under %g.' % (
               len(cues), shown, total, 100*shown/total, max(r[6] for r in table), MAX_CPS),
           'First cue at %.2f s. Last cue ends at %.2f s; the final %.2f s carry no text.' % (cues[0][0], cues[-1][1], total-cues[-1][1]), '',
           ' no  chap  into    start     end   clock years        cps  text']
    for i, cid, a, b, y_a, y_b, cps, text in table:
        out.append('%3d  %s  %5.2f  %7.3f %7.3f  %7.2f to %7.2f  %4.1f  %s' % (i, cid, a-by_id[cid]['a']/FPS, a, b, y_a, y_b, cps, text.replace('\n', ' / ')))
    ev = screen_events(by_id)
    if ev:
        out += ['', 'Dated events from ../screen_times.md and the cue on screen at that moment (or the nearest cue in the chapter):']
        for cid, sec, yr, what in ev:
            t = by_id[cid]['a']/FPS+sec
            on = [row for row in table if row[2] <= t <= row[3]]
            if on: note = 'cue %d on screen' % on[0][0]
            else:
                near = min((row for row in table if row[1] == cid), key=lambda row: min(abs(row[2]-t), abs(row[3]-t)), default=None)
                note = 'no cue in this chapter' if near is None else 'no cue; nearest is cue %d, %s' % (
                    near[0], 'starting %.1f s later' % (near[2]-t) if near[2] > t else 'ended %.1f s earlier' % (t-near[3]))
            out.append('  %s %5.1f s  %s  %-45s %s' % (cid, sec, yr, what, note))
    out += ['', 'Chapters (YouTube form):']+['%s %s' % (mmss(r['a']/FPS), r['title']) for r in rows]
    put('Caption-check.txt', '\n'.join(out)+'\n')
    if not quiet: print('\n'.join(out))
    print('make_cues.py: %d cues pass every rule. Wrote cues.json, new-en.srt, en.vtt, timeline.csv, chapters.txt, Caption-check.txt' % len(cues))


if __name__ == '__main__':
    main()
