from extras import *
a='141874223 141875000 141874998 132049685 132117631 159632445 61797005 61803539 62125746 62232348 71348005 88854230 169875821 61860999 152198002 50140238 20634685 12260485 54174698 54174707 54174696 54174700 54174704 54174693 54174690 54174697 54174702 54174708 54174689'.split()
p=dict(prop='imageinfo',pageids='|'.join(a),iiprop='url|size|sha1|extmetadata',iiextmetadatafilter='Artist|LicenseShortName|LicenseUrl|ImageDescription|DateTimeOriginal|Credit|UsageTerms',iiextmetadatalanguage='en')
if not all(Path('cache/info/'+k+'.json').exists() for k in a):saveinfo(retrieve(p))
for k in a:
 d=info(k)
 print(k,d['year'],d['license'],d['width'],d['height'],round(d['bytes']/1e6,2),d['author'][:22],d['description'][:55])
