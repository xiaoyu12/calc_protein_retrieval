from nl import *
import urllib.request,urllib.parse,time
from concurrent.futures import ThreadPoolExecutor
print('given categories',Counter(r['category'] for r in M.values()))
G=re.compile(r'^(PF00535|PF13641|PF13632|PF03142|PF08407|PF01501|PF00685|PF03567|PF13469|PF17784|PF00884|PF00704|PF00150|PF01522|PF03016|PF00852|PF02709|PF00534|PF00933|PF01915|PF05679|PF13896)$')
h=[(a,U[a]['Protein names'][:60],sorted(pf(a))) for a in M if any(G.match(p) for p in pf(a))]; print('polysaccharide enzyme domains in new set',len(h),h[:8])
kw=[(a,U[a]['Protein names'][:60]) for a in M if re.search(r'transferase|chitin|hyaluron|chondroitin|heparan|sulfatase|glycosid|chitinase|polysaccharide',U[a]['Protein names'].split(' [')[0],re.I)]; print('names',len(kw),kw[:15])
print('chitin-binding PF01607',sum('PF01607' in pf(a) for a in M))
T={'molluscs':6447,'stony corals':6125,'sea urchins':7625,'diatoms':2836,'human':9606}
F={'chitin synthase':'(xref:pfam-PF03142 OR protein_name:"chitin synthase")','chitinase GH18':'xref:pfam-PF00704','chitin deacetylase':'xref:pfam-PF01522','sulfotransferase':'(xref:pfam-PF00685 OR xref:pfam-PF03567)','sulfatase':'xref:pfam-PF00884','GT2':'xref:pfam-PF00535','GT8':'xref:pfam-PF01501','GH5':'xref:pfam-PF00150','hyaluronan synthase':'protein_name:"hyaluronan synthase"'}
def n(q):
    for t in range(3):
        try: return int(urllib.request.urlopen('https://rest.uniprot.org/uniprotkb/search?'+urllib.parse.urlencode({'query':q,'size':1,'format':'list'}),timeout=12).headers['X-Total-Results'])
        except Exception as e: time.sleep(1+t)
    return 'ERR'
J=[(f,t) for f in F for t in T]
with ThreadPoolExecutor(4) as p: R=dict(zip(J,p.map(lambda x:n(f'{F[x[0]]} AND taxonomy_id:{T[x[1]]}'+(' AND reviewed:true' if x[1]=='human' else '')),J)))
print('family',*T,sep='\t'); [print(f,*[R[(f,t)] for t in T],sep='\t') for f in F]
