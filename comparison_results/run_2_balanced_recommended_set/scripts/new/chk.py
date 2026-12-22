from assign import *
X={a:assign(a) for a in M}
nm=lambda a:re.split(r' \(| \[',U[a]['Protein names'])[0][:50]
print('P-type calcium named'); 
for a in ('P54209','O34431','P37278'): print(a,nm(a),best[a],U[a]['Function [CC]'][:200])
print('PMCA->SERCA',[(a,nm(a),U[a]['Organism'][:20],best[a]) for a in M if a in best and X[a][0]=='PMCA' and FL[best[a][0]]=='SERCA'])
print('PTHR31767',[nm(a) for a in M if 'PTHR31767' in pth(a)]); print('TRP/CTL',[(a,nm(a)) for a in best if X[a][0]=='TRP' and FL[best[a][0]]=='CTL'])
print('PF20393/YbcF',[(a,nm(a),U[a]['Gene Ontology (molecular function)'],U[a]['Function [CC]'][:200]) for a in M if 'PF20393' in pf(a) or a=='O34823'])
print('aCA odd',[(a,nm(a),U[a]['Pfam'],U[a]['Organism'][:25]) for a in M if X[a][0]=='aCA' and (pf(a)-{'PF00194','PF01391','PF24517'} or 'Dioscorin' in nm(a) or 'Bifunc' in nm(a))])
print('nacrein no CA',[(a,nm(a),len(S[a]),U[a]['Pfam'],U[a]['Organism'][:25]) for a in M if X[a][0]=='Nacrein-noCA'])
print('LYS/other02 named Ca',[(a,nm(a),U[a]['Function [CC]'][10:130]) for a in M if X[a][0]=='OFF-other02' and nm(a)[:7] in('Calcium','Protein','Selenop','Glycine','25-hydr')][:14])
# nearest neighbour with >=50% cover of shorter, different label
nb={}
for l in open(W+'bl/n2n.tsv'):
    q=l.split('\t'); a,b=q[:2]
    if a==b or float(q[7])<60: continue
    nb.setdefault(a,[]).append((float(q[7]),b,float(q[2]),int(q[3])))
T=defaultdict(list); have=same=0
for a,v in nb.items():
    v.sort(reverse=True); s,b,p,L=v[0]; have+=1
    if X[a][0]==X[b][0]: same+=1
    else: T[(X[a][0],X[b][0])].append((a,b,p,L,s,nm(a),nm(b)))
print('with neighbour',have,'same label',same)
for k,v in sorted(T.items(),key=lambda x:-len(x[1])): print(len(v),k,v[:4])
