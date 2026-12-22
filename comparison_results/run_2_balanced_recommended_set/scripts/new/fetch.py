import csv,sys,time,urllib.request,urllib.parse
from concurrent.futures import ThreadPoolExecutor
W='WORK_DIR/new/up/'
ids=[r['protein_id'] for r in csv.DictReader(open('new.csv'))]
B=[ids[i:i+100] for i in range(0,len(ids),100)]
def go(i):
    u='https://rest.uniprot.org/uniprotkb/accessions?'+urllib.parse.urlencode(dict(accessions=','.join(B[i]),format='tsv',size=500,fields='accession,id,protein_name,gene_names,organism_name,organism_id,lineage,reviewed,length,fragment,xref_interpro,xref_pfam,xref_panther,go_id,go_f,go_p,go_c,cc_function,ec,sequence'))
    for t in range(4):
        try:
            d=urllib.request.urlopen(u,timeout=50).read().decode(); open(f'{W}{i:03d}.tsv','w').write(d); return d.count('\n')-1
        except Exception as e: err=e; time.sleep(2+3*t)
    return repr(err)
with ThreadPoolExecutor(3) as p: r=list(p.map(go,range(len(B))))
print(r, sum(x for x in r if isinstance(x,int)))
