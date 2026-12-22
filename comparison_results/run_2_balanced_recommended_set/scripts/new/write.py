from assign import *
X={a:assign(a) for a in M}
sfb={p for a in M if X[a][0]=='OFF-boron' for p in pth(a) if ':' in p}
print('SLC4 sharing boron subfamily',sfb,[(a,U[a]['Protein names'][:50],U[a]['Organism'][:25]) for a in M if X[a][0]=='SLC4' and pth(a)&sfb])
def fix(a,old,new,basis,cf): assert X[a][0]==old,(a,X[a]); X[a]=(new,basis,cf)
for a in ('O34431','P37278','P54209'): fix(a,'P-ATPase-uncl','SERCA','UniProt calcium ATPase; closest existing protein is SERCA-type (BLASTP)','medium')
fix('A0A4V1E413','Nacrein-noCA','aCA','Fragment 100% identical to nacrein Q27908 (BLASTP)','medium')
fix('A0AAD9USG1','SOMP','SAARP','87% identical to acidic protein B8UU74 over 63 residues (BLASTP)','medium')
fix('A0A210PT05','ShellMP-other','Shell-NTD','41% identical to A0A6J8BC64 (PF29058) over 391 residues (BLASTP)','medium')
fix('Q7YWA5','ShellMP-other','Shematrin','100% identical to shematrin-2beta A0A068CMR3 over 72 residues (BLASTP)','medium')
fix('Q9HGM6','SLC4','OFF-boron','47% identical to boron transporter P53838 (BLASTP)','medium')
fix('Q47910','OFF-other02','CaT-other','UniProt function: ATP-driven calcium transport; not a P-type ATPase','low')
for a in M:
    l,b,c=X[a]
    if l=='bCA' and 'PF20393' in pf(a): X[a]=(l,'Pfam PF20393 (putative carbonic anhydrase)','low')
    if l=='aCA' and (pf(a)-{'PF00194','PF01391','PF24517'} or 'Dioscorin' in U[a]['Protein names']) and c=='high': X[a]=(l,b+'; fused to another domain or a dioscorin storage protein','medium')
    if l=='CaCA-uncl': X[a]=(l,b,'medium')
    if 'PTHR12323' in pth(a) or 'PTHR15759' in pth(a): X[a]=(l,b,'low')
n20=0
for a in M:
    if X[a][0]=='SLC4' and pth(a)&sfb: X[a]=('SLC4','Pfam PF00955; PANTHER subfamily shared with boron transporters, so substrate uncertain','medium'); n20+=1
print('SLC4 lowered',n20,Counter(' '.join(U[a]['Organism'].split()[:1]) for a in M if 'substrate uncertain' in X[a][1]))
# duplicates: identical sequence, same species (genus + epithet)
sp=lambda a:' '.join(U[a]['Organism'].split()[:2]).lower()
PREF={'P36640','P0ABB8','P0ABE9','P0DSY1','P9WPS9','P9WPJ7','P9WPJ9','Q2R4J1','B7FQY4','B7FXP8'}
g=defaultdict(list)
for a in M: g[(S[a],sp(a))].append(a)
drop={}
for v in g.values():
    if len(v)<2: continue
    k=sorted(v,key=lambda a:(U[a]['Reviewed']!='reviewed',a not in PREF,a))[0]
    for a in v:
        if a!=k: assert X[a][0]==X[k][0]; drop[a]=k
seqs=defaultdict(list)
for a in M:
    if a not in drop: seqs[S[a]].append(a)
cross=[v for v in seqs.values() if len(v)>1]
assert all(len({sp(a) for a in v})==len(v) and len({X[a][0] for a in v})==1 for v in cross)
clean=lambda s:' '.join(s.split())
lab=list(ALL); keep=sorted((a for a in M if a not in drop),key=lambda a:(ALL[X[a][0]][0],X[a][0].startswith('OFF'),lab.index(X[a][0]),a))
def w(p,h,rs):
    with open(p,'w',encoding='utf-8',newline='') as f:
        for r in [h]+rs: assert len(r)==len(h) and not any(set(x)&set('\t\r\n') for x in r),r; f.write('\t'.join(r)+'\n')
row=lambda a:[a,U[a]['Entry Name'],clean(U[a]['Protein names']),CAT[ALL[X[a][0]][0]],ALL[X[a][0]][1],X[a][0]]
H=['accession','entry_name','protein_name','category_name','subcategory_name','subcategory_label']
w('new_proteins_categories.tsv',H,[row(a) for a in keep])
w('new_proteins_evidence.tsv',['accession','organism','original_category','assigned_category','subcategory_label','subcategory_is_new','likely_off_target','assignment_confidence','assignment_basis'],
  [[a,U[a]['Organism'],M[a]['category'],ALL[X[a][0]][0],X[a][0],'no' if X[a][0] in OLD else 'yes','yes' if X[a][0].startswith('OFF') else 'no',X[a][2],X[a][1]] for a in keep])
w('new_removed_duplicates.tsv',['removed_accession','removed_protein_name','removed_organism','kept_accession','kept_organism','subcategory_label'],[[a,clean(U[a]['Protein names']),U[a]['Organism'],k,U[k]['Organism'],X[k][0]] for a,k in drop.items()])
with open('new_proteins_dedup.fasta','w',newline='') as f:
    for a in keep: f.write(f'>{a}\n{S[a]}\n')
# verify by re-reading
R=list(csv.DictReader(open('new_proteins_categories.tsv',encoding='utf-8'),delimiter='\t',quoting=csv.QUOTE_NONE)); fa={}
for l in open('new_proteins_dedup.fasta'):
    l=l.strip()
    if l[0]=='>': k=l[1:]
    else: fa[k]=l
assert [r['accession'] for r in R]==list(fa) and len(fa)==len(R)==len(M)-len(drop) and all(fa[a]==S[a] for a in fa) and set(fa)|set(drop)==set(M)
lab2=defaultdict(set)
for r in R+FINAL: lab2[r['subcategory_label']].add((r['category_name'],r['subcategory_name']))
assert all(len(v)==1 for v in lab2.values()) and not {r['accession'] for r in R}&{r['accession'] for r in FINAL}
off=[r for r in R if r['subcategory_label'].startswith('OFF')]
print('rows',len(R),'dropped',len(drop),drop); print('cross-species identical groups',len(cross),'proteins',sum(map(len,cross)))
print('off',len(off),'on',len(R)-len(off)); 
for c in sorted(CAT): 
    q=[r for r in R if r['category_name'][:2]==c]; o=[r for r in q if r in off]; print(c,len(q),'on',len(q)-len(o),'off',len(o))
on=[r for r in R if r not in off]; print('on in existing subcats',sum(r['subcategory_label'] in OLD for r in on),len({r['subcategory_label'] for r in on if r['subcategory_label'] in OLD}),'| new subcats',sum(r['subcategory_label'] in NEW for r in on),len({r['subcategory_label'] for r in on if r['subcategory_label'] in NEW}))
print('conf on',Counter(X[r['accession']][2] for r in on)); print('moved category',sum(M[r['accession']]['category']!=r['category_name'][:2] for r in R))
print('labels',Counter((r['category_name'][:2],r['subcategory_label']) for r in R))
par={a:a for a in keep}
def fd(x):
    while par[x]!=x: x=par[x]
    return x
for l in open(W+'bl/n2n.tsv'):
    q=l.split('\t'); a,b=q[:2]
    if a!=b and a in par and b in par and sp(a)==sp(b) and float(q[2])>=95 and int(q[3])>=.9*max(int(q[4]),int(q[5])): par[fd(a)]=fd(b)
print('near-identical same-species extras',len(keep)-len({fd(a) for a in keep}))
sub={a for a in keep for b in keep if a!=b and sp(a)==sp(b) and len(S[a])<len(S[b]) and S[a] in S[b]}; print('contained',len(sub),sub)
