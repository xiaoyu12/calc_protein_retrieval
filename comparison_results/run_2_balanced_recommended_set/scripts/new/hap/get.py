import sys,re,time,urllib.request,urllib.parse
from concurrent.futures import ThreadPoolExecutor
sys.path.insert(0,'WORK_DIR/new')
W='WORK_DIR/new/hap/'
from assign import P2
WANT='GDT1 HKA CaV-alpha1 CaV-aux CatSper TRP TPC CNGC GLR SOCE IP3R-RyR ER-Ca-reg TMBIM Mito-Ca MS-CaCh CaT-other CaBP Annexin CaM-sig'.split()
Q={('pth',l,p):'xref:panther-'+p for p,l in P2.items() if l in WANT}
Q[('pth','HKA','PTHR43294')]='xref:panther-PTHR43294'
for l,p in [('iCA','PF27546'),('csoSCA','PF08936'),('GDT1','PF01169'),('iontrans','PF00520'),('TRP','PF08016'),('TRP','PF06011'),('SOCE','PF07856'),('IP3R-RyR','PF08709'),('IP3R-RyR','PF01365'),('IP3R-RyR','PF02815'),('IP3R-RyR','PF01956'),('ER-Ca-reg','PF05197'),('TMBIM','PF01027'),('Mito-Ca','PF04678'),('Mito-Ca','PF07766'),('MS-CaCh','PF02714'),('MS-CaCh','PF07810'),('CaT-other','PF14798'),('CaT-other','PF10233'),('CaT-other','PF00876'),('Annexin','PF00191')]: Q[('pf',l,p)]='xref:pfam-'+p
FL='accession,id,protein_name,gene_names,organism_name,organism_id,lineage,reviewed,length,fragment,xref_interpro,xref_pfam,xref_panther,go_id,go_f,go_p,go_c,cc_function,ec,sequence'
def get(k):
    u='https://rest.uniprot.org/uniprotkb/search?'+urllib.parse.urlencode({'query':f'({Q[k]}) AND (taxonomy_id:2830)','size':500,'format':'tsv','fields':FL}); out=[]
    while u:
        for t in range(4):
            try: r=urllib.request.urlopen(u,timeout=40); d=r.read().decode(); break
            except Exception as e: time.sleep(1+2*t); d=None
        if d is None: return k,None
        L=d.rstrip('\n').split('\n'); out+=L[1:]; h=L[0]; tot=int(r.headers['X-Total-Results']); m=re.search(r'<([^>]+)>; rel="next"',r.headers.get('Link') or ''); u=m and m.group(1)
    assert len(out)==tot,(k,len(out),tot); return k,(h,out)
rows={}; hit={}; fail=[]
with ThreadPoolExecutor(4) as p:
    for k,v in p.map(get,Q):
        if v is None: fail.append(k); continue
        h=v[0]
        for l in v[1]: a=l.split('\t')[0]; rows[a]=l; hit.setdefault(a,[]).append('|'.join(k))
open(W+'cand.tsv','w').write(h+'\tmarkers\n'+''.join(rows[a]+'\t'+','.join(hit[a])+'\n' for a in rows)); print('failed',fail,'entries',len(rows),'queries',len(Q))
