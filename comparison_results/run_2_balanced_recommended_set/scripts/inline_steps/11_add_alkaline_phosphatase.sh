# Add the alkaline phosphatase to the candidates list and verify
cp haptophyte_candidates.tsv WORK_DIR/new/only/haptophyte_candidates.before.tsv
ENV_DIR/pkzilla/bin/python - <<'E'
import csv
B='WORK_DIR/new/only/haptophyte_candidates.before.tsv';F='haptophyte_candidates.tsv'
ref=next(x for x in csv.DictReader(open('new_proteins_categories.tsv'),delimiter='\t') if x['accession']=='P05186')
row=['A0A0D3JRC3','A0A0D3JRC3_EMIH1','Alkaline phosphatase',ref['category_name'],ref['subcategory_name'],ref['subcategory_label'],'Emiliania huxleyi (strain CCMP1516)','yes','possible',
'Closest Swiss-Prot protein: Membrane-bound alkaline phosphatase (27% identity over 656 residues, E=3e-42); domain PF00245; also matches human tissue-nonspecific alkaline phosphatase P05186 (26% identity over 602 residues, E=5e-37); family is clear but a role in calcification is not shown']
L=open(F,newline='').read().splitlines(True); nl='\r\n' if L[0].endswith('\r\n') else '\n'
i=next(k for k,l in enumerate(L) if l.split('\t')[3].startswith('06_')); L.insert(i,'\t'.join(row)+nl)
open(F,'w',newline='').write(''.join(L))
R=lambda f:list(csv.reader(open(f),delimiter='\t')); o,n=R(B),R(F)
assert n[i]==row and n[:i]+n[i+1:]==o and all(len(x)==10 for x in n) and len({x[0] for x in n})==len(n)
print(len(o)-1,'->',len(n)-1,'line',i+1); print(*n[i],sep='\n')
E
