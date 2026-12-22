from aud import *
U=xl("biomineralization_proteins_selections.updated.xlsx")
C={r['category_slug'][:2]:r['category_slug'] for r in U}
LAB={
'alpha_carbonic_anhydrase':'aCA','beta_carbonic_anhydrase':'bCA','gamma_carbonic_anhydrase':'gCA','delta_carbonic_anhydrase':'dCA','slc4_bicarbonate_anion_exchanger':'SLC4','bicarbonate_transporter_like_unverified':'HCO3T-unv',
'cax_ca_h_exchanger':'CAX','ccx_cation_ca_exchanger':'CCX','nckx_slc24_exchanger':'NCKX','ncx_na_ca_exchanger':'NCX','na_ca_exchangers':'CaCA-uncl','hv1_proton_channel':'HV1','v_atpase':'V-ATPase','na_k_atpase':'NKA','p2a_serca_type_ca_atpase':'SERCA','p2b_pmca_type_ca_atpase':'PMCA','p3a_h_atpase_like':'P3A-ATPase','p1b_heavy_metal_atpase':'P1B-ATPase','tmem94_p_type_like':'TMEM94','p_type_atpase_unclassified':'P-ATPase-uncl',
'acidic_matrix_and_gpa':'GPA','coccolith_scale_associated_proteins':'CSAP','c_type_lectin_domain_adhesion':'CTL','other_lectin_domain_adhesion':'Lectin-other','fibronectin_type_ii_domain_adhesion':'FnII','fibronectin_type_iii_domain_adhesion':'FnIII','mam_domain_adhesion':'MAM','sel1_like_repeat_adhesion':'Sel1','pentapeptide_repeat_matrix_candidates':'PentaRep-matrix','pentapeptide_repeat_thylakoid_lumen_like':'PentaRep-lumen',
'gh3_xylosidase_arabinofuranosidase':'GH3','gh5_glycoside_hydrolase':'GH5','glycoside_hydrolase_other':'GH-other','gt2_family_glycosyltransferase':'GT2','gt8_family_glycosyltransferase':'GT8','glycosyltransferase_other_family':'GT-other','n_glycan_processing':'N-glycan-proc','protein_n_glycosylation_gt':'N-glyc-GT','protein_o_glycosyltransferase':'O-glyc-GT','sulfatase':'Sulfatase','sulfotransferase':'SulfoT',
'actin_cytoskeleton_linked':'Actin','ap1_adaptor_complex':'AP1','ap2_adaptor_complex':'AP2','ap1_ap2_beta_adaptin':'AP1-2-beta','ap4_adaptor_complex':'AP4','ap_adaptor_complex_other':'AP-other','clathrin':'Clathrin','copi_coat':'COPI','copii_sar1_gtpase':'SAR1','dynamin':'Dynamin','ehd_dynamin_like_atpase':'EHD','plastid_dynamin_arc5_fzl':'ARC5-FZL','l_type_lectin_cargo_receptor':'LTL','p4_atpase_lipid_flippase':'P4-ATPase','q_snare_t_snare':'Q-SNARE','r_snare_v_snare':'R-SNARE','syntaxin_binding_protein_unverified':'STXBP-unv','rab_gap':'RabGAP','rab_gdi_rep':'RabGDI-REP','rab_gtpase':'Rab',
'14_3_3_protein':'14-3-3','cdpk_calcium_dependent_kinase':'CDPK','nonspecific_plc_phosphoesterase':'NPC','pi_plc':'PI-PLC','sam_tir_signaling_adaptor':'SAM-TIR'}
F=[ # accessions, expected old subcategory, new category, new subcategory
("A0A0M3SAN3 A0A0M4J421 R1F3Q8 A0A0D3K2A1",'ap1_ap2_beta_adaptin','05','ap4_adaptor_complex'),
("A0A7S0LD16 A0A7S0LF77",'ap_adaptor_complex_other','05','ap4_adaptor_complex'),
("A0A0D3JCN5 R1E347 A0A7S0Q657",'dynamin','05','plastid_dynamin_arc5_fzl'),
("A0A7S4BHP0 A0A7S0LL71",'r_snare_v_snare','05','q_snare_t_snare'),
("A0A7S4F3Y4",'q_snare_t_snare','05','syntaxin_binding_protein_unverified'),
("A0A7S0NYW2 A0A7S0J6Q4 A0A7S0J736",'p_type_atpase_unclassified','02','p3a_h_atpase_like'),
("A0A0D3IW72 R1C0F8 A0A7S3RWS2 A0A7S3W584",'fibronectin_type_iii_domain_adhesion','04','gh3_xylosidase_arabinofuranosidase'),
("A0A7S3X6R4 R1EE06",'other_lectin_domain_adhesion','04','glycosyltransferase_other_family'),
("A0A0D3IBF8",'gt2_family_glycosyltransferase','04','glycosyltransferase_other_family'),
("R1EN43",'glycosyltransferase_other_family','04','gt2_family_glycosyltransferase'),
("A0A7S0L9Y2",'glycosyltransferase_other_family','04','sulfotransferase'),
("A0A0D3IGH1 R1DHS6",'gt2_family_glycosyltransferase','04','protein_o_glycosyltransferase'),
("A0A0D3JUL1",'gt2_family_glycosyltransferase','04','protein_n_glycosylation_gt')]
new={}
for acc,old,c,s in F:
    for a in acc.split(): assert a not in new; new[a]=(old,c,s)
out=[]
for r in U:
    a=r['accession']; en=FA[a][0].split('|')[2].split()[0]
    assert not r.get('entry_name') or r['entry_name']==en,(a,en)
    c,s=r['category_slug'][:2],r['go_updated_subcategory']
    if a in new: assert s==new[a][0],(a,s); c,s=new[a][1:]
    row=[a,en,r['protein_name'].strip(),C[c],s,LAB[s]]; assert all(x and not set(x)&set('\t\r\n') for x in row),row
    out.append(row)
assert len(set(LAB.values()))==len(LAB) and {x[4] for x in out}==set(LAB)
order={s:i for i,s in enumerate(LAB)}
out.sort(key=lambda x:(x[3],order[x[4]],x[0]))
with open('calcification_proteins_categories.tsv','w',encoding='utf-8',newline='') as f:
    f.write('\t'.join(['accession','entry_name','protein_name','category_name','subcategory_name','subcategory_label'])+'\n')
    for x in out: f.write('\t'.join(x)+'\n')
print(len(out),'rows',len(new),'relabelled; cross-category',sum(B0!=new[a][1] for a,B0 in ((r['accession'],r['category_slug'][:2]) for r in U if r['accession'] in new)))
