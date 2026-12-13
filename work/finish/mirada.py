"""Print unlettered photographs at native resolution from the film's GPU rolls."""
import csv,sys
from pathlib import Path
from PIL import ImageCms
from positiu import Lab,root
out=Path('../outputs/Stills')
qa=root/'qa/mirada'
rows={(v["Sequence"],int(v["Sequence frame"])):v for v in csv.DictReader((root/'frame-index.csv').open())}
icc=ImageCms.ImageCmsProfile(ImageCms.createProfile('sRGB')).tobytes()
def stills(argv):
    lab=Lab(titles=False)
    for arg in argv:
        k,i=arg.split('.')
        row=rows[k,int(i)]
        n=int(row["Roll frame"])
        if k.startswith(('DN','DV')) and row['Film roll'] not in {'DN08','EN08','DV07'}:raise ValueError(row)
        im=lab.still(k,n)
        assert im.size==(3840,2160)
        f=qa/(arg+'.jpg')
        im.save(f,quality=98,subsampling=0,icc_profile=icc,optimize=True)
        print(arg,row['MM SS FF'],row['Scene'],row['Animation frame'],f.stat().st_size,flush=True)
if __name__=='__main__':stills(sys.argv[1:])
