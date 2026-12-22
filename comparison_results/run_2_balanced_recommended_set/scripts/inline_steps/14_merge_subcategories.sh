# Apply the three merges to both tables and verify them
B=WORK_DIR/new/before_merge; mkdir -p $B; cp calcification_proteins_categories.tsv calcification_proteins_final.fasta new_proteins_filtered_categories.tsv new_proteins_filtered_evidence.tsv new_proteins_filtered.fasta new_proteins_categories.tsv haptophyte_candidates.tsv $B/
ENV_DIR/pkzilla/bin/python - $B <<'E'
import sys,csv,re
from collections import Counter
B=sys.argv[1]+'/'
K=('ca_dependent_kinase_and_phosphatase','CaK-PP');N=('protein_n_glycosylation','N-glyc');T=('other_ca_transport_protein','CaT-other')
M={'CDPK':K,'CaM-sig':K,'N-glyc-GT':N,'N-glycan-proc':N,'CaCA-uncl':T}
R=lambda f:list(csv.reader(open(f,encoding='utf-8'),delimiter='\t',quoting=csv.QUOTE_NONE))
def edit(f,fn):
    L=open(B+f,encoding='utf-8',newline='').read().splitlines(True);h=L[0].rstrip('\r\n').split('\t');out=[L[0]];c=0
    for l in L[1:]:
        e=l[len(l.rstrip('\r\n')):];r=l.rstrip('\r\n').split('\t');s=fn(r[:],h);c+=s!=r;out.append('\t'.join(s)+e)
    open(f,'w',encoding='utf-8',newline='').write(''.join(out));return c
def cat(r,h):
    i,j=h.index('subcategory_name'),h.index('subcategory_label')
    if r[j] in M:r[i],r[j]=M[r[j]]
    return r
def ev(r,h):
    j=h.index('subcategory_label')
    if r[j] in M:
        if r[j]=='CaCA-uncl':r[h.index('subcategory_is_new')]='yes'
        r[j]=M[r[j]][1]
    return r
H,C,E='calcification_proteins_categories.tsv','new_proteins_filtered_categories.tsv','new_proteins_filtered_evidence.tsv'
print('is_new of CaT-other',{r[5] for r in R(B+E) if r[4]=='CaT-other'},{r[5] for r in R(B+E) if r[4]=='CaCA-uncl'})
for f,fn in((H,cat),(C,cat),(E,ev)):
    c=edit(f,fn);o,n=R(B+f),R(f);assert len(o)==len(n) and [r[0] for r in o]==[r[0] for r in n]
    print(f,'rows changed',c,'of',len(n)-1)
for f in(H,C):
    for o,n in zip(R(B+f),R(f)):assert o[:4]==n[:4] and ((n[4],n[5])==M[o[5]] if o[5] in M else o==n)
h,c,e=R(H)[1:],R(C)[1:],R(E)[1:]
one={}
for r in h+c:assert one.setdefault(r[5],(r[3],r[4]))==(r[3],r[4])
assert {r[0]:r[5] for r in c}=={r[0]:r[4] for r in e}
hs,cs={r[4] for r in h},{r[4] for r in c}
print(len(h),len(hs),'|',len(c),len(cs),'| shared',len(hs&cs),'union',len(hs|cs))
hc,cc=Counter(r[5] for r in h),Counter(r[5] for r in c)
for l in('CaK-PP','N-glyc','CaT-other'):print(l,one[l],hc[l],cc[l])
print({k:len({r[4] for r in h if r[3][:2]==k}) for k in('01','02','03','04','05','06')},{k:len({r[4] for r in c if r[3][:2]==k}) for k in('01','02','03','05','06')})
E
for f in calcification_proteins_final.fasta new_proteins_filtered.fasta new_proteins_categories.tsv haptophyte_candidates.tsv; do cmp $f $B/$f && echo "$f unchanged"; done
