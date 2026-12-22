from look import *
import glob
SUB={'iCA':('01','iota_carbonic_anhydrase'),'GDT1':('02','gdt1_tmem165_ca_h_antiporter'),'HKA':('02','h_k_atpase'),'CaV-alpha1':('02','voltage_gated_ca_channel_alpha1'),'CaV-aux':('02','voltage_gated_ca_channel_auxiliary'),'CatSper':('02','catsper_sperm_ca_channel'),'TRP':('02','trp_and_polycystin_channel'),'TPC':('02','two_pore_ca_channel'),'CNGC':('02','cyclic_nucleotide_gated_channel'),'SOCE':('02','store_operated_ca_entry_orai_stim'),'IP3R-RyR':('02','er_ca_release_channel'),'TMBIM':('02','tmbim_bax_inhibitor_ca_leak'),'Mito-Ca':('02','mitochondrial_ca_transport'),'MS-CaCh':('02','mechanosensitive_ca_channel'),'CaT-other':('02','other_ca_transport_protein'),'CaBP':('02','calcium_binding_protein'),'Annexin':('02','annexin'),'CaM-sig':('06','ca_calmodulin_kinase_and_phosphatase')}
RX={'iCA':r'^Metal-independent carbonic','GDT1':r'GDT1|PAM71|divalent cation/proton antiporter','HKA':r'^Potassium-transporting ATPase alpha','CaV-alpha1':r'^Muscle calcium channel subunit alpha-1|^Dihydropyridine-sensitive|^(Voltage-dependent|Voltage-gated|Probable voltage-dependent).*calcium channel.*alpha-?1|CCH1','CaV-aux':r'calcium channel subunit (alpha-2|beta|gamma)','CatSper':r'^Cation channel sperm',
'TRP':r'transient.receptor.potential|^Polycystin|^Mucolipin','TPC':r'^Two pore','CNGC':r'^(Putative |Probable )?Cyclic nucleotide-gated','SOCE':r'^Protein orai|release-activated calcium|STIMATE|^Stromal interaction','IP3R-RyR':r'^Inositol 1,4,5-trisphosphate(-gated calcium channel| receptor(?!-inter))|^Ryanodine|^Calcium load-activated','TMBIM':r'Bax inhibitor|LIFEGUARD|Golgi anti-apoptotic',
'Mito-Ca':r'uniporter|^Calcium uptake protein|proton/calcium exchanger|LETM1|^Transmembrane protein 65','MS-CaCh':r'^Hyperosmolality-gated|^CSC1|^Transmembrane channel-like','CaT-other':r'^Sodium/bile acid cotransporter 7|^Calcium channel flower|^Calcium homeostasis modulator|^Pannexin','CaBP':r'^Neuronal calcium sensor|^Calbindin|^Sorcin|^Translationally-controlled tumor|^Flagellar calcium','Annexin':r'^Annexin','CaM-sig':r'^Calcium/calmodulin-dependent protein kinase (type|kinase)|protein phosphatase 2B cat|^Protein phosphatase 3 cat|^Calcineurin subunit A'}
DEF={'PF27546':'iCA','PF01169':'GDT1','PF07856':'SOCE','PF08709':'IP3R-RyR','PF01027':'TMBIM','PF04678':'Mito-Ca','PF07766':'Mito-Ca','PF10507':'Mito-Ca','PF12400':'SOCE','PF02714':'MS-CaCh','PF08016':'TRP','PF07810':'MS-CaCh','PF00191':'Annexin','PF06011':'TRP'}
CH={'CaV-alpha1','TRP','TPC','CNGC'}

# sequences already held
def fa(p):
    d={};k=None
    for l in open(p):
        l=l.strip()
        if l.startswith('>'): k=l[1:].split()[0]; k=k.split('|')[1] if '|' in k else k; d[k]=''
        else: d[k]+=l
    return d
held={}
for p in glob.glob(P+'0[1-6]_*.fasta')+[P+'excluded_offtarget_proteins.fasta',P+'new.fasta']: held.update(fa(p))
hs=set(held.values())
sp2=lambda a:' '.join(R[a]['Organism'].split()[:2])
CALC=('Emiliania huxleyi',)
TOP=defaultdict(list)
for l in open('c2sp.tsv'):
    q=l.rstrip('\n').split('\t'); TOP[q[0]].append(re.sub(r'^\S+ ','',q[8]).split(' OS=')[0])
res={}; rej=Counter(); have=0
for a,r in R.items():
    if a in held or r['Sequence'] in hs: have+=1; continue
    pf=set(filter(None,r['Pfam'].split(';'))); mk={m.split('|')[1] for m in r['markers'].split(',')}-{'iontrans','ER-Ca-reg','GLR'}
    s=SP.get(a); t=re.sub(r'^\S+ ','',s[-1]).split(' OS=')[0] if s else ''; e=float(s[5]) if s else 1; al=int(s[2]) if s else 0; pid=float(s[1]) if s else 0
    m=[l for l in RX if t and re.search(RX[l],t,re.I)]
    lab=lev=None
    d=[DEF[p] for p in DEF if p in pf]
    if m:
        l=m[0]; chan=l not in CH or al>=300 or (al>=150 and pf&{'PF00520','PF08016'})
        if l=='TRP' and 'Polycystin-1' in t and al<300: chan=False
        ok=(l in mk or l in d)
        if e<=1e-10 and al>=100 and chan and ok: lab,lev=l,'strong'
        elif (ok and chan and e<=1e-5) or (e<=1e-10 and al>=150 and chan): lab,lev=l,'possible'
        if lab=='CaM-sig' and 'kinase' in t.lower(): lev='strong' if pid>=40 and al>=250 else 'possible'
    if lab=='CaV-alpha1':
        ca=all(re.search(RX[lab],x,re.I) for x in TOP[a]); lev='strong' if ca and (al>=1000 or (lev=='strong')) else 'possible'
    if not lab and d and (not s or e>1e-10 or al<100): lab,lev=d[0],'possible'
    if not lab: rej['no similarity to any curated protein' if not s else 'closest curated protein is a different family']+=1; continue
    b=('Closest Swiss-Prot protein: '+t+f' ({pid:.0f}% identity over {al} residues, E={e:.0e})') if s else 'Defining domain only ('+';'.join(p for p in DEF if p in pf)+'); no Swiss-Prot match'
    res[a]=(lab,lev,b+('' if not s or not (set(p for p in DEF if p in pf)) else '; domain '+';'.join(p for p in DEF if p in pf)))
# duplicates within
g=defaultdict(list)
for a in res: g[(R[a]['Sequence'],sp2(a))].append(a)
dup={}
for v in g.values():
    v=sorted(v,key=lambda a:(not a.startswith('A0A0D3'),a))
    for a in v[1:]: dup[a]=v[0]
CAT={r['category_name'][:2]:r['category_name'] for r in csv.DictReader(open(P+'calcification_proteins_categories.tsv',encoding='utf-8'),delimiter='\t',quoting=csv.QUOTE_NONE)}
o=list(SUB); K=sorted((a for a in res if a not in dup),key=lambda a:(o.index(res[a][0]),res[a][1]!='strong',sp2(a),a))
H='accession entry_name protein_name category_name subcategory_name subcategory_label organism calcifying_species evidence_level evidence'.split()
rows=[[a,R[a]['Entry Name'],R[a]['Protein names'].strip(),CAT[SUB[res[a][0]][0]],SUB[res[a][0]][1],res[a][0],R[a]['Organism'],'yes' if sp2(a) in CALC else 'no',res[a][1],res[a][2]] for a in K]
with open(P+'haptophyte_candidates.tsv','w',encoding='utf-8',newline='') as f:
    for r in [H]+rows: assert len(r)==10 and not any(set(x)&set('\t\r\n') for x in r); f.write('\t'.join(r)+'\n')
chk=list(csv.DictReader(open(P+'haptophyte_candidates.tsv',encoding='utf-8'),delimiter='\t',quoting=csv.QUOTE_NONE))
assert len(chk)==len({r['accession'] for r in chk})==len(K) and not {r['accession'] for r in chk}&set(held)
newlab={(r['category_name'],r['subcategory_name'],r['subcategory_label']) for r in csv.DictReader(open(P+'new_proteins_categories.tsv',encoding='utf-8'),delimiter='\t',quoting=csv.QUOTE_NONE)}
assert all((r['category_name'],r['subcategory_name'],r['subcategory_label']) in newlab for r in chk)
print('retrieved',len(R),'held',have,'rejected',dict(rej),'dups',len(dup),'kept',len(K)); print(Counter(r['evidence_level'] for r in chk),Counter((r['calcifying_species'],r['evidence_level']) for r in chk)); print(Counter(sp2(a) for a in K))
for l in o:
    v=[r for r in chk if r['subcategory_label']==l]; print(l,len(v),'strong',sum(r['evidence_level']=='strong' for r in v),'Ehux',sum(r['calcifying_species']=='yes' for r in v),'Ehux strong',sum(r['calcifying_species']=='yes' and r['evidence_level']=='strong' for r in v))
import random; random.seed(1)
for r in random.sample(chk,14): print(r['accession'],r['protein_name'][:35],r['subcategory_label'],r['evidence_level'],r['evidence'][:150])
