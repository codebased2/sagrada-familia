from pathlib import Path
exec(Path("select_samples.py").read_text().split("sheet('random'")[0])
for i,j,n in [(397,409,3),(409,423,3),(447,459,3),(459,471,3),(471,485,3)]:
    sheet(f'check-{i}-{j-1}',range(i,j),n,w,h,m)
sheet('end-right',range(511,527),4,420,252,lambda i:m(i).crop((368,198,608,342)))
sheet('action',range(404,428),4,320,300,lambda i:m(i).crop((190,77,414,287)))
