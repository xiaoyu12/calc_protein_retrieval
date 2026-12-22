# Write and verify the filtered copies of the new protein files
ls new_proteins_*filtered* 2>/dev/null; md5sum new_proteins_categories.tsv new_proteins_dedup.fasta new_proteins_evidence.tsv > WORK_DIR/new/only/before.md5
ENV_DIR/pkzilla/bin/python - <<'E'
import csv
from collections import Counter
DROP=set('Galaxin SOMP ShellMP-other Shematrin Shell-NTD SAARP SpiculeMP BoneTooth Lustrin Nacrein-noCA Perlustrin ER-Ca-reg HKA CatSper GLR csoSCA'.split()); assert len(DROP)==16
def tsv(src,dst,keep):
    L=open(src,encoding='utf-8',newline='').read().splitlines(True); h=L[0].rstrip('\r\n').split('\t'); i=h.index('accession')
    out=[l for l in L[1:] if keep(l.rstrip('\r\n').split('\t'),h)]
    open(dst,'x',encoding='utf-8',newline='').write(L[0]+''.join(out)); return [l.split('\t')[i] for l in out]
lab=lambda r,h:r[h.index('subcategory_label')] not in DROP
a=tsv('new_proteins_categories.tsv','new_proteins_filtered_categories.tsv',lab); S=set(a)
b=tsv('new_proteins_evidence.tsv','new_proteins_filtered_evidence.tsv',lambda r,h:r[h.index('accession')] in S)
def fa(p):
    d={};k=None
    for l in open(p,encoding='utf-8',newline=''):
        if l[0]=='>': k=l[1:].split()[0]; k=k.split('|')[1] if '|' in k else k; assert k not in d; d[k]=l
        else: d[k]+=l
    return d
F=fa('new_proteins_dedup.fasta'); open('new_proteins_filtered.fasta','x',encoding='utf-8',newline='').write(''.join(v for k,v in F.items() if k in S))
# re-read and check
R=lambda f:list(csv.DictReader(open(f,encoding='utf-8'),delimiter='\t'))
n=R('new_proteins_filtered_categories.tsv'); o=R('new_proteins_categories.tsv'); G=fa('new_proteins_filtered.fasta'); H=R('calcification_proteins_categories.tsv')
assert n==[x for x in o if x['subcategory_label'] not in DROP]
assert set(G)==set(a)==set(b) and len(a)==len(S)==len(b)==1552 and all(G[k]==F[k] for k in G)
gone={x['subcategory_label'] for x in o}-{x['subcategory_label'] for x in n}; assert gone==DROP
s={x['subcategory_name'] for x in n}; hs={x['subcategory_name'] for x in H}
print(len(n),'proteins',len(s),'subcats; shared with haptophyte',len(s&hs),'only new',sorted(s-hs),'union',len(s|hs))
print('removed',len(o)-len(n),Counter(x['category_name'][:2] for x in n),{c:len({x['subcategory_name'] for x in n if x['category_name'][:2]==c}) for c in ('01','02','03','05','06')})
E
md5sum -c WORK_DIR/new/only/before.md5; ls -la new_proteins_filtered*
