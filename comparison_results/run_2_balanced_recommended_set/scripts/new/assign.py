from nl import *
FINAL=list(csv.DictReader(open('calcification_proteins_categories.tsv',encoding='utf-8'),delimiter='\t',quoting=csv.QUOTE_NONE))
CAT={r['category_name'][:2]:r['category_name'] for r in FINAL}
OLD={r['subcategory_label']:(r['category_name'][:2],r['subcategory_name']) for r in FINAL}
FL={r['accession']:r['subcategory_label'] for r in FINAL}
NEW={ # label: (category, subcategory)
'iCA':('01','iota_carbonic_anhydrase'),'csoSCA':('01','carboxysomal_carbonic_anhydrase'),
'GDT1':('02','gdt1_tmem165_ca_h_antiporter'),'HKA':('02','h_k_atpase'),
'CaV-alpha1':('02','voltage_gated_ca_channel_alpha1'),'CaV-aux':('02','voltage_gated_ca_channel_auxiliary'),'CatSper':('02','catsper_sperm_ca_channel'),
'TRP':('02','trp_and_polycystin_channel'),'TPC':('02','two_pore_ca_channel'),'CNGC':('02','cyclic_nucleotide_gated_channel'),'GLR':('02','plant_glutamate_receptor_like_channel'),
'SOCE':('02','store_operated_ca_entry_orai_stim'),'IP3R-RyR':('02','er_ca_release_channel'),'ER-Ca-reg':('02','er_ca_store_regulator'),'TMBIM':('02','tmbim_bax_inhibitor_ca_leak'),
'Mito-Ca':('02','mitochondrial_ca_transport'),'MS-CaCh':('02','mechanosensitive_ca_channel'),'CaT-other':('02','other_ca_transport_protein'),
'CaBP':('02','calcium_binding_protein'),'Annexin':('02','annexin'),
'Galaxin':('03','galaxin'),'SAARP':('03','skeletal_acidic_protein'),'SOMP':('03','skeletal_organic_matrix_protein_other'),'SpiculeMP':('03','spicule_matrix_protein'),
'Shematrin':('03','shematrin'),'Shell-NTD':('03','shell_matrix_n_terminal_domain_protein'),'ShellMP-other':('03','shell_matrix_protein_other'),'Lustrin':('03','lustrin'),'Perlustrin':('03','perlustrin'),
'Nacrein-noCA':('03','nacrein_like_without_ca_domain'),'BoneTooth':('03','vertebrate_bone_tooth_mineralization'),
'CaM-sig':('06','ca_calmodulin_kinase_and_phosphatase'),
'OFF-CA-like':('01','offtarget_carbonic_anhydrase_like_non_ca'),'OFF-boron':('01','offtarget_boron_transporter'),
'OFF-LGIC':('02','offtarget_neurotransmitter_gated_channel'),'OFF-receptor':('02','offtarget_receptor_or_ligand'),'OFF-ion':('02','offtarget_non_calcium_ion_transporter'),'OFF-other02':('02','offtarget_other_calcium_keyword'),
'OFF-keyword03':('03','offtarget_matrix_name_match_only')}
ALL={**OLD,**NEW}; assert not set(OLD)&set(NEW) and len({v[1] for v in ALL.values()})==len(ALL)
P2={ # PANTHER family -> label (category 02 input)
'PTHR31503':'CAX','PTHR37958':'CaCA-uncl','PTHR12266':'CCX','PTHR10846':'NCKX','PTHR11878':'NCX','PTHR12608':'GDT1','PTHR10263':'V-ATPase','PTHR10336':'PI-PLC','PTHR12825':'Q-SNARE','PTHR11566':'Dynamin',
'PTHR45628':'CaV-alpha1'}
def add(lab,s):
    for x in s.split(): assert 'PTHR'+x not in P2,x; P2['PTHR'+x]=lab
add('CaV-aux','10166 11824 12107 15025 31767'); add('CatSper','46923 47077 47131 47193 21665'); add('TPC','46988 46768 46474')
add('TRP','10117 13800 10582 47143 12127 10877 46730 31145 35859'); add('CNGC','45638 45651'); add('GLR','34836')
add('SOCE','31501 15136 31735'); add('IP3R-RyR','45816 46399 13715 20917'); add('ER-Ca-reg','12454 14106 23085 43681 10516 12366 10656 12323'); add('TMBIM','23291')
add('Mito-Ca','13462 12294 14360 33904 14009 21706'); add('MS-CaCh','13018 46604 39142 31323 23302'); add('CaT-other','32261 13314 34115 28019 15759 18640')
add('CaBP','23055 19972 46735 11991 46311 47977 23064 34524'); add('Annexin','10502'); add('CaM-sig','24347 45673')
add('OFF-LGIC','18945 18966 10125 11690')
add('OFF-receptor','24247 10489 14076 12015 46099 24229 24232 13874 24248 45620 11486 21137 24060 24061 11394 24231 24233 12027 11471 24082 24040 11348 22650 24366 24369 45842')
add('OFF-ion','45820 45630 24089 15819 46141 10153 10037 11767 11743 22911 46673 12308')
PRO=lambda a: any(t in U[a]['Taxonomic lineage'] for t in ('Bacteria','Archaea'))
def assign(a):
    r=U[a]; n=r['Protein names']; nl=n.lower(); d=pf(a); i=ipr(a); p={x for x in pth(a) if ':' not in x}; c=M[a]['category']; rev=r['Reviewed']=='reviewed'
    if c=='01':
        if 'PF00955' in d: return ('OFF-boron','Pfam PF00955; name: boron transporter','high' if rev else 'medium') if 'boron transporter' in nl else ('SLC4','Pfam PF00955','high')
        if 'PF00194' in d or 'IPR036398' in i:
            if re.search(r'carbonic anhydrase-related|tyrosine-protein phosphatase|opg105|inactive carbonic',nl): return 'OFF-CA-like','Pfam PF00194 but protein has no carbonic anhydrase role (UniProt name)','high'
            return 'aCA','Pfam PF00194' if 'PF00194' in d else 'InterPro IPR036398','high'
        if 'PF08936' in d: return 'csoSCA','Pfam PF08936','high'
        if re.search(r'carbon disulfide hydrolase|carbonyl sulfide hydrolase',nl): return 'OFF-CA-like','beta-CA fold (PF00484), but the enzyme uses CS2/COS','high'
        if 'PF00484' in d or 'IPR001765' in i: return 'bCA','Pfam PF00484' if 'PF00484' in d else 'InterPro IPR001765','high' if 'PF00484' in d else 'medium'
        if 'IPR036874' in i: return 'bCA','InterPro IPR036874 superfamily only','low'
        if 'PF27546' in d: return 'iCA','Pfam PF27546','high'
        if 'IPR011004' in i or 'PF00132' in d: return 'gCA','InterPro IPR011004 (gamma-CA)','high' if rev and '4.2.1.' in r['EC number'] else 'medium'
        return 'OFF-CA-like','No carbonic anhydrase or SLC4 domain','high'
    if c=='02':
        if p&{'PTHR42861','PTHR43294','PTHR24093'} :
            b=PT.get(a)
            return b
        for x in sorted(p):
            if x in P2:
                l=P2[x]; cf='high' if rev else 'medium'
                if l=='NCX' and 'magnesium/proton' in nl: return 'OFF-ion','PANTHER '+x+'; name: Mg2+/H+ exchanger','high'
                if l=='NCKX' and PRO(a): return 'CaCA-uncl','PANTHER '+x+', prokaryotic member','medium'
                if l=='CAX' and 'PF03733' in d: cf='low'
                if l=='OFF-ion' or l.startswith('OFF'): cf='high'
                if l in('TMBIM','CaBP','CaT-other','ER-Ca-reg','Dynamin'): cf='medium'
                return l,'PANTHER '+x,cf
        if p=={'PTHR24351'} and 'kinase c ' in nl: return 'CaM-sig','PANTHER PTHR24351; name: protein kinase C','medium'
        if d&{'PF00001','PF00002','PF00003'}: return 'OFF-receptor','Pfam GPCR domain','high'
        return 'OFF-other02','No Ca2+ or H+ transport family matched','medium'
    # category 03
    if 'coccolith scale associated' in nl: return 'CSAP','UniProt name','medium'
    if 'PF24748' in d or 'galaxin' in nl: return 'Galaxin','Pfam PF24748' if 'PF24748' in d else 'UniProt name','high' if 'PF24748' in d else 'low'
    if re.search(r'spicule matrix|sm30 alpha',nl): return 'SpiculeMP','UniProt name'+('; Pfam '+';'.join(sorted(d)) if d else ''),'high' if rev else 'medium'
    if 'PF29351' in d or re.search(r'aspartic and glutamic acid-rich|coral acid rich|skeletal aspartic',nl): return 'SAARP','Pfam PF29351' if 'PF29351' in d else 'UniProt name','high' if 'PF29351' in d or rev else 'medium'
    if 'PF00629' in d: return 'MAM','Pfam PF00629','high'
    if 'skeletal organic matrix' in nl: return 'SOMP','UniProt name'+('; Pfam '+';'.join(sorted(d)) if d else ''),'high' if rev else 'low'
    if 'PF29058' in d: return 'Shell-NTD','Pfam PF29058','high' if 'shell matrix protein' in nl else 'medium'
    if 'shematrin' in nl: return 'Shematrin','UniProt name','high' if rev else ('low' if re.search('Octopus|Biomphalaria',r['Organism']) else 'medium')
    if 'lustrin' in nl and 'perlustrin' not in nl: return ('Lustrin','UniProt name; Pfam '+';'.join(sorted(d)) if d else 'UniProt name','high' if d&{'PF00095','PF14625'} else 'low') if 'PF00076' not in d else ('OFF-keyword03','Named lustrin, but its domain is an RNA-binding RRM (PF00076)','medium')
    if 'perlustrin' in nl: return 'Perlustrin','UniProt name'+('; Pfam PF00219' if 'PF00219' in d else ''),'high' if 'PF00219' in d or rev else 'low'
    if 'nacrein' in nl: return 'Nacrein-noCA','UniProt name; no carbonic anhydrase domain found','low'
    if 'PF00059' in d or ('perlucin' in nl and 'PF17517' not in d): return 'CTL','Pfam PF00059' if 'PF00059' in d else 'UniProt name (perlucin)',('high' if rev else 'medium') if 'PF00059' in d else 'low'
    if re.search(r'osteopontin|integrin-binding sialo|dentin|enamelin|ameloblastin|amelogenin|gla protein|osteocalcin|phosphoglycoprotein|^sparc|alkaline phosphatase, tissue',nl): return 'BoneTooth','UniProt name','high'
    if re.search(r'glutamic acid-rich|perq|selenoprotein|sphingosine|cyclin-d|perlucin',nl): return 'OFF-keyword03','Name match only; domains: '+(';'.join(sorted(d)) or 'none'),'medium' if d else 'low'
    return 'ShellMP-other','UniProt name','high' if rev else 'medium'
# P-type ATPases by UniProt name, falling back to best hit in the final set
best={}
for l in open(W+'bl/n2f.tsv'):
    q=l.split('\t')
    if q[0] not in best or float(q[7])>best[q[0]][2]: best[q[0]]=(q[1],float(q[2]),float(q[7]),float(q[6]))
PT={}
for a in M:
    if pth(a)&{'PTHR42861','PTHR43294','PTHR24093'} and M[a]['category']=='02':
        n=U[a]['Protein names'].split(' [')[0]; f=[x for x in pth(a) if ':' not in x][0]; hi='high' if U[a]['Reviewed']=='reviewed' else 'medium'; ev='PANTHER '+f+'; UniProt name'
        if re.search(r'Magnesium-transporting|exporting P-type|sodium-transporting ATPase4',n): v=('OFF-ion',ev,'high')
        elif n.startswith('Sodium/potassium-transporting'): v=('NKA',ev,hi)
        elif n.startswith('Potassium-transporting'): v=('HKA',ev,hi)
        elif re.search(r'cation-transporting ATPase [A-Z]\b|CtpE|cation-transporting P-type|pma1|Cation-transporting ATPase CA1',n): v=('P-ATPase-uncl',ev,'low')
        elif f=='PTHR24093': v=('PMCA',ev,hi)
        elif f=='PTHR42861': v=('SERCA',ev,hi)
        else: v=('P-ATPase-uncl',ev,'low')
        PT[a]=v
if __name__=='__main__':
    X={a:assign(a) for a in M}
    g=defaultdict(list)
    for a in X: g[X[a][0]].append(a)
    for l in ALL:
        if l not in g: continue
        v=g[l]; n=Counter(re.split(r' \(| \[',U[a]['Protein names'])[0][:42] for a in v)
        print(f"{ALL[l][0]} {l} {len(v)} {dict(Counter(X[a][2] for a in v))} :: "+'|'.join(x for x,_ in n.most_common(200 if l in('OFF-other02','OFF-ion','P-ATPase-uncl','OFF-CA-like','OFF-keyword03','ShellMP-other','CaT-other','ER-Ca-reg','CaBP') else 6)))
    print('--- labels vs best hit in final set'); T=Counter((X[a][0],FL[best[a][0]]) for a in best if X[a][0]!=FL[best[a][0]] and best[a][2]>=60)
    for k,c in T.most_common(60): print(c,k)
    print([(a,X[a],U[a]['Protein names'][:50],U[a]['Organism'][:30],FL[best[a][0]] if a in best else None) for a in M if X[a][0]=='P-ATPase-uncl'])
