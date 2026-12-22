from nl import *
import csv
keep={r['accession'] for r in csv.DictReader(open('new_proteins_categories.tsv'),delimiter='\t')}
print('all',len(M),'kept',len(keep))
k=[c for c in next(iter(U.values())) if 'rganism' in c or 'axon' in c]; print(k)
o=next(c for c in k if c.startswith('Organism'))
print(Counter(U[a][o] for a in keep).most_common(30))
print('columns',list(next(iter(M.values())))) 
