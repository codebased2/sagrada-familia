from assets import *
sf='Sagrada Família'
groups={'26':['Construction of the # in 2026','search_# Barcelona 2026','Christ Tower of the #'],'N':['Portal of Hope of the #','Portal of Faith of the #','Nativity Facade of the #','General views of the Nativity Facade of the #','Nativity facade towers of the #','Portal of Charity of the #'],'P':['Passion Facade of the #','General views of the Passion Facade of the #','Passion facade towers of the #','Pediment of the Passion Facade of the #'],'G':['Glory Facade of the #','Remote views of the Glory Facade of the #','Apse of the #'],'I':['Interior of the nave of the #','Interiors of the #','Ceiling of the nave of the #','Ceiling of the Choir, Crossing and Nave of the #'],'W':['Stained-glass windows of the #']+['Stained-glass windows of the '+side+' of the #' for side in ['West Aisle','East Aisle','Apse','South-West Transept','North-East Transept','Nave']],'C':['Aerial photographs of the #','Remote views of the #','Views from the #','search_Barcelona Eixample aerial','Aerial photographs of Barcelona','Panoramics of Barcelona'],'T':['Towers of the #','Virgin Tower of the #','Four evangelists towers of the #','Architectural elements of the #'],'B':['Construction of the # in '+str(y) for y in [2025,2024,2023,2022,2021,2020,2019,2016,2014,2010]]}
def resolve(g):
    out={}
    for q in groups[g]:
        n=Path('cache/'+q.replace('#',sf)+'.json')
        if not n.exists():continue
        data=json.loads(n.read_text())['query']
        for c in data.get('categorymembers',data.get('search',[])):
            if c['ns']!=6:continue
            t=c['title'][5:]
            if not t.lower().endswith(('.jpg','.jpeg')) or re.search('Gegant|LABW|19[0-9]{2}[- ]|200[0-8][- ]|Glory facade - Sagrada Familia 2011 0[2345678]',t):continue
            if q.startswith('search_#') and c['pageid']<180000000:continue
            out[str(c['pageid'])]=t
    return out
if __name__=='__main__':
    ids=[]
    for g in sys.argv[1:] or list(groups):
        out=resolve(g); print(g,len(out),flush=True)
        ids+=list(out)
    getmeta(ids,5)
