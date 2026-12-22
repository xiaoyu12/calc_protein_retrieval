from collections import Counter
B='WORK_DIR/new/before_off/'
rd=lambda p:[l.split('\t') for l in open(p,encoding='utf-8').read().splitlines()]
C=rd(B+'new_proteins_categories.tsv'); E=rd(B+'new_proteins_evidence.tsv')
fa={}
for l in open(B+'new_proteins_dedup.fasta'):
    l=l.strip()
    if l[0]=='>': k=l[1:]
    else: fa[k]=l
ev={r[0]:r for r in E[1:]}
off={r[0] for r in C[1:] if r[4].startswith('offtarget_')}
assert len(C)==2708 and len(off)==611 and off=={a for a,r in ev.items() if r[6]=='yes'} and [r[0] for r in C]==[r[0] for r in E]
def w(p,rows):
    with open(p,'w',encoding='utf-8',newline='') as f: f.writelines('\t'.join(r)+'\n' for r in rows)
w('new_proteins_categories.tsv',[C[0]]+[r for r in C[1:] if r[0] not in off])
w('new_proteins_evidence.tsv',[E[0][:6]+E[0][7:]]+[r[:6]+r[7:] for r in E[1:] if r[0] not in off])
w('new_removed_offtarget.tsv',[C[0]+['organism','reason']]+[r+[ev[r[0]][1],ev[r[0]][8]] for r in C[1:] if r[0] in off])
with open('new_proteins_dedup.fasta','w',newline='') as f:
    for r in C[1:]:
        if r[0] not in off: f.write(f'>{r[0]}\n{fa[r[0]]}\n')
# re-read and verify
c=rd('new_proteins_categories.tsv'); e=rd('new_proteins_evidence.tsv'); o=rd('new_removed_offtarget.tsv'); ids=[l[1:].strip() for l in open('new_proteins_dedup.fasta') if l[0]=='>']
src={}
for l in open('new.fasta'):
    l=l.strip()
    if l[0]=='>': k=l[1:]
    else: src[k]=l
L=open('new_proteins_dedup.fasta').read().split('\n')
assert ids==[r[0] for r in c[1:]]==[r[0] for r in e[1:]] and len(set(ids))==2096 and len(o)==612
assert all(src[L[i][1:]]==L[i+1] for i in range(0,len(ids)*2,2))
assert {len(r) for r in c}=={6} and {len(r) for r in e}=={8} and {len(r) for r in o}=={8} and not any('offtarget' in x for r in c for x in r)
d=rd('new_removed_duplicates.tsv')[1:]
assert set(ids)|{r[0] for r in o[1:]}|{r[0] for r in d}==set(src)
print(len(ids),Counter(r[3][:2] for r in c[1:]),len({r[4] for r in c[1:]}),'subcats; conf',Counter(r[6] for r in e[1:])); print(e[0]); print('dup rows with partner removed',[(r[0],r[3]) for r in d if r[3] in off])
