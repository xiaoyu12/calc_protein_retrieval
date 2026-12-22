import urllib.request,urllib.parse,time,csv
from concurrent.futures import ThreadPoolExecutor
F={'GDT1':'xref:pfam-PF01169','HKA':'xref:panther-PTHR43294','CaV-alpha1':'xref:panther-PTHR45628','any ion_trans channel':'xref:pfam-PF00520','CaV-aux beta':'xref:panther-PTHR11824','CaV-aux a2d':'xref:panther-PTHR10166','CatSper1':'xref:panther-PTHR47193','TRP polycystin':'xref:panther-PTHR10877','TRPV':'xref:panther-PTHR10582','TRPM':'xref:panther-PTHR13800','TRPML':'xref:panther-PTHR12127','PKD channel domain':'xref:pfam-PF08016','TPC1':'xref:panther-PTHR46988','TPC(46474)':'xref:panther-PTHR46474','CNGC':'xref:panther-PTHR45638','GLR':'xref:panther-PTHR34836','iGluR':'xref:panther-PTHR18966','ORAI':'xref:pfam-PF07856','STIM':'xref:panther-PTHR15136','IP3R/RyR':'xref:pfam-PF08709','RIH':'xref:pfam-PF01365','TMCO1':'xref:pfam-PF01956','TRIC':'xref:pfam-PF05197','TMBIM':'xref:pfam-PF01027','MCU':'xref:pfam-PF04678','MICU':'xref:panther-PTHR12294','LETM1':'xref:pfam-PF07766','OSCA':'xref:panther-PTHR13018','MscS-like(31323)':'xref:panther-PTHR31323','TMC':'xref:pfam-PF07810','CALHM':'xref:pfam-PF14798','flower':'xref:pfam-PF10233','Annexin':'xref:pfam-PF00191','CaMK2':'xref:panther-PTHR24347','calcineurin A':'xref:panther-PTHR45673','csoSCA':'xref:pfam-PF08936','iota/MICAH':'xref:pfam-PF27546','Galaxin':'xref:pfam-PF24748','SAARP':'xref:pfam-PF29351','Shell-NTD':'xref:pfam-PF29058','Spicule SM50':'xref:panther-PTHR36148','Lustrin(PF14625)':'xref:pfam-PF14625','IGFBP':'xref:pfam-PF00219','SPARC':'xref:panther-PTHR13866','galaxin name':'protein_name:galaxin','shematrin name':'protein_name:shematrin','lustrin name':'protein_name:lustrin'}
def n(q):
    u='https://rest.uniprot.org/uniprotkb/search?'+urllib.parse.urlencode({'query':q,'size':1,'format':'list'})
    for t in range(4):
        try: return int(urllib.request.urlopen(u,timeout=25).headers['X-Total-Results'])
        except Exception as e: err=e; time.sleep(1+2*t)
    return repr(err)
def g(k): return k,n(f'({F[k]}) AND (taxonomy_id:2830)'),n(f'({F[k]}) AND (taxonomy_id:2903)')
print('all haptophyte entries',n('taxonomy_id:2830'))
with ThreadPoolExecutor(3) as p:
    for r in p.map(g,F): print(*r,sep='\t')
