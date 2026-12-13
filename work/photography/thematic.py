from report import *
batch=Path('cache/priority.txt').read_text().split()
groups=[
('Nativity  /  carved portals',[33,28,5,4,17,11,12,76,84,123]),
('Passion  /  sculpture and structure',[37,6,41,64,74,75,79,85,86,124,125,126,127,128,112]),
('Nave  /  light and glass',[1,2,14,61,30,69,70,71,82,83,132,133]),
('Interior  /  crossing and apse',[10,19,20,3,22,42,60,67,68,72,73,87,88]),
('Interior  /  material and scale',[16,35,81,113,117,129,134,135,136,137]),
('Construction  /  2010–2019',[36,53,21,40,39,111,38,56,57,58,59,110]),
('Central towers  /  2021–2023',[46,51,52,43,44,45,49,54,47,48,55,18]),
('New profile  /  2024–2026',[130,8,50,98,99,100,101,102,13,34,7,9]),
('Construction  /  April 2026',[91,92,93,65,95,94,96,97,66]),
('Construction  /  façades and models',[27,29,31,77,78,89,90,114,115]),
('Belfries and viewpoints',[62,63,80,118,119,120,121,122]),
('Eixample  /  adjacent blocks',[15,26,32,103,104,116,131]),
('Barcelona  /  long views',[23,24,25,105,106,107,108,109])]
def verify():
    indices=[idx for _,idxs in groups for idx in idxs]
    print('Missing',set(range(1,len(batch)+1))-set(indices))
    print('Repeated',[i for i,n in Counter(indices).items() if n>1])
    print('Total',len(indices))
def run():
    verify()
    out=Path('sheets');out.mkdir(exist_ok=True)
    mapping=[]
    for i,(title,indices) in enumerate(groups):
        ids=[batch[idx-1] for idx in indices if Path('raw/'+batch[idx-1]+'.jpg').exists()]
        file=f'sheets/{i+1:02}.jpg'
        if ids:
            make_sheet(ids,file,title,f'Contact sheet   /   {i+1:02}')
            for j,k in enumerate(ids):
                d=info(k)
                mapping.append(dict(sheet=file,topic=title,row=j//4+1,column=j%4+1,id=k,title=d['title'],year=d['year'],author=d['author'],license=d['license'],license_url=d['license_url'],source_url=d['source_url'],local_file=d['local_file']))
    tabulate(mapping,'sheet_index.csv')
if __name__=='__main__':
    if len(sys.argv)>1:verify()
    else:run()
