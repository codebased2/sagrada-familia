"""frame_of.py YEAR ...  -> first frame after the cold open whose clock year reaches YEAR (reads timeline.csv through clock.Ctx)."""
import sys; sys.path[:0]=['/home/claude/film']
import clock
c=clock.Ctx()
for a in sys.argv[1:]:
    y=float(a); f=next((f for f in range(c.rows[0]['b'], c.N) if c.year(f)>=y), c.N-1); print(a, f, round(c.year(f),2), c.chapter(f)['id'])
