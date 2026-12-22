import sys,re
from collections import defaultdict,Counter
O=sys.argv[1];B={}
for l in open(O+'/back.tsv'):
    f=l.rstrip('\n').split('\t');B.setdefault(f[0],[]).append((re.sub(r'^\S+ ','',f[6]).split(' OS=')[0][:55],f[1],f[3],f[4]))
G=defaultdict(dict);Q=defaultdict(set);tot=Counter(l.split('|')[1].strip() for l in open(O+'/q.fa') if l[0]=='>')
for l in open(O+'/hit.tsv'):
    f=l.rstrip('\n').split('\t');a,g=f[0].split('|');Q[g].add(a);t=f[1]
    if t not in G[g] or float(f[5])>float(G[g][t][5]):G[g][t]=f
for g in tot:
    print(f'\n## {g}: {len(Q[g])}/{tot[g]} queries hit, {len(G[g])} E.hux proteins')
    c=Counter(B.get(t,[('no Swiss-Prot match',)])[0][0] for t in G[g]);print('  closest:',c.most_common(7))
    for t,f in sorted(G[g].items(),key=lambda x:-float(x[1][5]))[:3]:print('  ',t,'id',f[2],'len',f[3],'e',f[4],'qcov',f[6],'scov',f[7],'->',B.get(t,['none'])[0])
