#!/usr/bin/env python3
"""Cluj airport film: labels for the on-screen passenger counter.

  python3 make_counter.py

Reads   ../research/passengers.csv   year,passengers,kind,source_url   (kind: count, estimate or unknown)
Writes  counter.json                 [[year, "label"], ...] with one entry for every year that has a row, in year order
Labels, ready to draw:
  count                      "1,395 passengers"
  estimate, up to 2026       "about 32,000 (estimate)"        "about 3.5 million (estimate)"
  unknown, up to 2026        "no figure found"
  any figure after 2026      "target: 5 million (planned)"    (a strategy target, not a count and not a traffic forecast)
  no figure after 2026       "forecast: no figure found"
A year with no row gets no entry: the research found nothing for 1917 to 1938 or 1940 to 1995. Python standard library only.
"""
import csv, json, os

HERE = os.path.dirname(os.path.abspath(__file__))
LAST_COUNTED_YEAR = 2026        # the film's "tonight" is December 2026; later years are forecasts


def round_figure(n):
    if n >= 1000000: return ('%.2f' % (n/1e6)).rstrip('0').rstrip('.')+' million'
    return '{:,}'.format(n)


def main():
    out, last = [], 0
    with open(os.path.join(HERE, '..', 'research', 'passengers.csv'), encoding='utf-8-sig', newline='') as f:
        for r in csv.DictReader(f):
            year = int(r['year']); kind = r['kind'].strip(); raw = r['passengers'].strip()
            assert year > last, 'passengers.csv: years must rise (%d)' % year
            assert kind in ('count', 'estimate', 'unknown'), 'passengers.csv: unknown kind %r in %d' % (kind, year)
            assert (raw == '') == (kind == 'unknown'), 'passengers.csv: %d has kind %r but figure %r' % (year, kind, raw)
            last = year
            if year > LAST_COUNTED_YEAR:
                label = 'target: %s (planned)' % round_figure(int(raw)) if raw else 'forecast: no figure found'
            elif kind == 'count': label = '{:,} passengers'.format(int(raw))
            elif kind == 'estimate': label = 'about %s (estimate)' % round_figure(int(raw))
            else: label = 'no figure found'
            out.append([year, label])
    with open(os.path.join(HERE, 'counter.json'), 'w', encoding='utf-8', newline='\n') as f:
        f.write('[\n'+',\n'.join(' '+json.dumps(c, ensure_ascii=False) for c in out)+'\n]\n')
    print('make_counter.py: %d years, %d to %d' % (len(out), out[0][0], out[-1][0]))
    for y, s in out: print('  %d  %s' % (y, s))


if __name__ == '__main__':
    main()
