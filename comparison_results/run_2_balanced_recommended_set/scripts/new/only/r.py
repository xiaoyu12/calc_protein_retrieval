import sys
O=sys.argv[1];S={};k=None
for l in open(O+'/ehux.fa'):
    if l[0]=='>':k=l.split()[0][1:];S[k]=''
    else:S[k]+=l
h={l.split('\t')[1] for l in open(O+'/hit.tsv')}
open(O+'/h.fa','w').write(''.join(f'>{k}\n{S[k]}' for k in h));print(len(h),'E. huxleyi proteins hit')
