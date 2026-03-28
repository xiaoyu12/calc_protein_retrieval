# Run 2 Detailed Category Comparison

Generated on 2026-03-28 from the three local outputs:
- `codex_results/run_2`
- `deer_flow_output/run_2`
- `Biomni_lab_output/run_2`

This report compares the six shared calcification categories accession-by-accession, renders one 3-way Venn diagram per category, and evaluates the calcification relevance of each overlap subset from the prompt's perspective.

## Inorganic-carbon acquisition and carbonate chemistry

- Dataset sizes: Codex = 140, deer_flow = 131, Biomni = 182
- Triple overlap: 129; Codex-only: 3; deer_flow-only: 0; Biomni-only: 47

![Venn diagram](C:/Users/zhang/OneDrive - California State University San Marcos/workspace/OrthoFinder/calc_protein_retrieval/comparison_results/run_2_detailed_comparison/venn_01_inorganic_carbon_acquisition_and_carbonate_chemistry.svg)

| Subset | Count | Top proteins | Relevance | Notes |
| --- | ---: | --- | --- | --- |
| Codex only | 3 | Carbonate dehydratase-like protein (1); HCO3--transporter (1); Tentative Ca2+ interacting HCO3-transporter (1) | Medium | Codex-unique subset; contains many prompt-matching families but is less clean; dominant positive terms: hco3 (2) |
| deer_flow only | 0 |  | Low | No proteins fall into this region. |
| Biomni only | 47 | Aquaporin (32); Formate/nitrite transporter (6); Putative formate/nitrite transporter (3); Major intrinsic protein (2); Sulfate transporter (2); Formate/nitrite transporter family protein (1) | Low | Biomni-unique subset; is weakly aligned to the prompt; caution terms: aquaporin (32), formate (11), nitrite (11), major intrinsic protein (2); this looks like query broadening rather than a calcification-focused expansion |
| Codex + deer_flow only | 2 | HCO3 transporter (2) | High | paired support without Biomni; strongly enriched for prompt-matching families; dominant positive terms: hco3 (2) |
| Codex + Biomni only | 6 | Carbonic anhydrase (EC 4.2.1.1) (Carbonate dehydratase) (3); carbonic anhydrase (EC 4.2.1.1) (2); Putative gamma-type carbonic anhydrase (1) | High | paired support without deer_flow; strongly enriched for prompt-matching families; dominant positive terms: carbonic anhydrase (6) |
| deer_flow + Biomni only | 0 |  | Low | No proteins fall into this region. |
| All three | 129 | Bicarbonate transporter-like transmembrane domain-containing protein (48); Carbonic anhydrase (EC 4.2.1.1) (42); Carbonic anhydrase (EC 4.2.1.1) (Carbonate dehydratase) (20); Carbonic anhydrase (9); Gamma carbonic anhydrase (4); Gamma carbonic anhydrase family protein (3) | High | cross-agent core; strongly enriched for prompt-matching families; dominant positive terms: carbonic anhydrase (81), bicarbonate (48) |

## Calcium delivery and proton or pH homeostasis

- Dataset sizes: Codex = 205, deer_flow = 177, Biomni = 1437
- Triple overlap: 100; Codex-only: 99; deer_flow-only: 0; Biomni-only: 1260

![Venn diagram](C:/Users/zhang/OneDrive - California State University San Marcos/workspace/OrthoFinder/calc_protein_retrieval/comparison_results/run_2_detailed_comparison/venn_02_calcium_delivery_and_proton_pH_homeostasis.svg)

| Subset | Count | Top proteins | Relevance | Notes |
| --- | ---: | --- | --- | --- |
| Codex only | 99 | Cation-transporting P-type ATPase C-terminal domain-containing protein (28); Cation-transporting P-type ATPase N-terminal domain-containing protein (27); P-type ATPase A domain-containing protein (20); P-type ATPase C-terminal domain-containing protein (11); P-type ATPase N-terminal domain-containing protein (8); Vacuolar H+-ATPase V0 sector, subunits c (2) | Medium | Codex-unique subset; strongly enriched for prompt-matching families; dominant positive terms: p-type atpase (94), cation-transporting p-type atpase (55), vacuolar h+ (5); these are mostly ATPase-domain calcium or proton transport candidates that fit the prompt but were not recovered by the broader runs |
| deer_flow only | 0 |  | Low | No proteins fall into this region. |
| Biomni only | 1260 | EF-hand domain-containing protein (804); Calmodulin-lysine N-methyltransferase (80); Cation/H+ exchanger transmembrane domain-containing protein (75); Calmodulin (62); Cation/H+ exchanger domain-containing protein (51); Ion transport domain-containing protein (17) | Low | Biomni-unique subset; is weakly aligned to the prompt; dominant positive terms: cation/h+ (126), calcium (6), hydrogen channel (4); caution terms: ef-hand (808), calmodulin (143), calmodulin-lysine (80), atp synthase (54); this looks like query broadening rather than a calcification-focused expansion |
| Codex + deer_flow only | 3 | Vacuolar ATPase assembly protein VMA22 (3) | High | paired support without Biomni; strongly enriched for prompt-matching families; dominant positive terms: vma22 (3) |
| Codex + Biomni only | 3 | Cation-transporting P-type ATPase C-terminal domain-containing protein (1); Vacuolar H+-ATPase V1 sector, subunit F (1); Voltage-gated hydrogen channel 1 (Hydrogen voltage-gated channel 1) (1) | High | paired support without deer_flow; strongly enriched for prompt-matching families; dominant positive terms: cation-transporting p-type atpase (1), hydrogen channel (1), p-type atpase (1), vacuolar h+ (1) |
| deer_flow + Biomni only | 74 | V-type proton ATPase subunit a (20); V-type proton ATPase proteolipid subunit (17); V-type proton ATPase subunit G (8); V-type proton ATPase subunit S1/VOA1 transmembrane domain-containing protein (8); V-type proton ATPase subunit (6); V-type proton ATPase subunit C (5) | High | paired expansion without Codex; strongly enriched for prompt-matching families; dominant positive terms: v-type proton atpase (74) |
| All three | 100 | Sodium/calcium exchanger membrane region domain-containing protein (97); Calcium-transporting ATPase (EC 7.2.2.10) (2); Sodium/Calcium exchanger protein (1) | High | cross-agent core; strongly enriched for prompt-matching families; dominant positive terms: calcium (100), sodium/calcium (98), calcium-transporting atpase (2) |

## Organic matrix, crystal templating, and adhesion proteins

- Dataset sizes: Codex = 292, deer_flow = 398, Biomni = 707
- Triple overlap: 12; Codex-only: 280; deer_flow-only: 0; Biomni-only: 309

![Venn diagram](C:/Users/zhang/OneDrive - California State University San Marcos/workspace/OrthoFinder/calc_protein_retrieval/comparison_results/run_2_detailed_comparison/venn_03_organic_matrix_crystal_templating_and_adhesion.svg)

| Subset | Count | Top proteins | Relevance | Notes |
| --- | ---: | --- | --- | --- |
| Codex only | 280 | Pentapeptide repeat-containing protein (264); Pentapeptide repeat protein (16) | High | Codex-unique subset; strongly enriched for prompt-matching families; dominant positive terms: pentapeptide (280); these Codex-specific hits are useful because they capture pentapeptide-repeat matrix candidates absent from the other outputs |
| deer_flow only | 0 |  | Low | No proteins fall into this region. |
| Biomni only | 309 | EGF-like domain-containing protein (170); Tetratricopeptide repeat protein (102); Glutamate-rich WD repeat-containing protein 1 (7); Tetratricopeptide repeat protein 38 (5); Galectin (3); Laminin EGF-like domain-containing protein (3) | Low | Biomni-unique subset; is weakly aligned to the prompt; dominant positive terms: lectin (3); caution terms: egf-like (173), tetratricopeptide (121), von willebrand (2); this looks like query broadening rather than a calcification-focused expansion |
| Codex + deer_flow only | 0 |  | Low | No proteins fall into this region. |
| Codex + Biomni only | 0 |  | Low | No proteins fall into this region. |
| deer_flow + Biomni only | 386 | C-type lectin domain-containing protein (105); Fibronectin type-III domain-containing protein (102); MAM domain-containing protein (78); Sel1 repeat family protein (28); Fibronectin type III-like domain-containing protein (25); L-type lectin-like domain-containing protein (10) | High | paired expansion without Codex; strongly enriched for prompt-matching families; dominant positive terms: lectin (141), fibronectin (135), mam (78), sel1 (32) |
| All three | 12 | C-type lectin domain-containing protein (4); Fibronectin type-II domain-containing protein (3); Putative calcium binding protein (2); Fibronectin type III-like domain-containing protein (1); Polysacharide-associated, calcium-binding protein (Putative calcium binding protein) (1); Ricin B lectin domain-containing protein (1) | High | cross-agent core; strongly enriched for prompt-matching families; dominant positive terms: lectin (5), fibronectin (4), calcium binding (3), polysacharide-associated (1) |

## Matrix-polysaccharide biosynthesis and remodeling

- Dataset sizes: Codex = 290, deer_flow = 1676, Biomni = 2901
- Triple overlap: 136; Codex-only: 5; deer_flow-only: 294; Biomni-only: 1636

![Venn diagram](C:/Users/zhang/OneDrive - California State University San Marcos/workspace/OrthoFinder/calc_protein_retrieval/comparison_results/run_2_detailed_comparison/venn_04_matrix_polysaccharide_biosynthesis_and_remodeling.svg)

| Subset | Count | Top proteins | Relevance | Notes |
| --- | ---: | --- | --- | --- |
| Codex only | 5 | Asl1-like glycosyl hydrolase catalytic domain-containing protein (2); Glycosyl hydrolase family 92 domain-containing protein (2); Alpha-L-arabinofuranosidase 1 catalytic domain-containing protein (1) | High | Codex-unique subset; strongly enriched for prompt-matching families; dominant positive terms: glycosyl hydrolase (4) |
| deer_flow only | 294 | Alpha 1,4-glycosyltransferase domain-containing protein (67); Glycosyltransferase family 92 protein (47); Glycosyltransferase 61 catalytic domain-containing protein (43); Glycosyltransferase 2-like domain-containing protein (29); Glycosyltransferase family 28 N-terminal domain-containing protein (19); Glycosyltransferase subfamily 4-like N-terminal domain-containing protein (17) | High | deer_flow-unique subset; strongly enriched for prompt-matching families; dominant positive terms: glycosyltransferase (271), glucosyltransferase (19), deacetylase (3), polysaccharide (3) |
| Biomni only | 1636 | Sulfatase N-terminal domain-containing protein (299); Uncharacterized protein (143); Hexosyltransferase (EC 2.4.1.-) (97); Hydroxyproline O-arabinosyltransferase-like domain-containing protein (86); beta-glucosidase (EC 3.2.1.21) (74); Poly [ADP-ribose] polymerase (PARP) (EC 2.4.2.-) (65) | Low | Biomni-unique subset; is weakly aligned to the prompt; dominant positive terms: sulfatase (334), glycosyltransferase (8), glycosyl hydrolase (5); caution terms: uncharacterized (143), parp (70), poly [adp-ribose] (65), adp-ribosyltransferase (54) |
| Codex + deer_flow only | 133 | Glycosyltransferase 2-like domain-containing protein (118); Glycosyltransferase, family 8 (6); Glycosyltransferase (5); Family 2 glycosyl transferase (Glycosyltransferase, family 2) (1); Glycosyltransferase family 8 protein (1); Glycosyltransferase, family 2 (1) | High | paired support without Biomni; strongly enriched for prompt-matching families; dominant positive terms: glycosyltransferase (133) |
| Codex + Biomni only | 16 | Sulfatase N-terminal domain-containing protein (16) | High | paired support without deer_flow; strongly enriched for prompt-matching families; dominant positive terms: sulfatase (16) |
| deer_flow + Biomni only | 1113 | Sulfotransferase domain-containing protein (435); Sulfotransferase (83); O-fucosyltransferase family protein (54); Protein-tyrosine sulfotransferase (44); Glycoside hydrolase family 2 catalytic domain-containing protein (41); Glycoside hydrolase family 5 domain-containing protein (41) | High | paired expansion without Codex; strongly enriched for prompt-matching families; dominant positive terms: sulfotransferase (578), glycoside hydrolase (197), fucosyltransferase (93), mannosidase (69); caution terms: protein-tyrosine sulfotransferase (44) |
| All three | 136 | Glycoside hydrolase family 5 domain-containing protein (78); Glycosyltransferase 2-like domain-containing protein (38); Glycosyltransferase, family 8 (7); Glycoside hydrolase family 31 TIM barrel domain-containing protein (5); Glycoside hydrolase family 31 N-terminal domain-containing protein (4); Sulfotransferase domain-containing protein (2) | High | cross-agent core; strongly enriched for prompt-matching families; dominant positive terms: glycoside hydrolase (88), glycosyltransferase (46), sulfotransferase (2) |

## Coccolith-vesicle biogenesis, trafficking, and membrane remodeling

- Dataset sizes: Codex = 594, deer_flow = 1413, Biomni = 1962
- Triple overlap: 350; Codex-only: 2; deer_flow-only: 6; Biomni-only: 681

![Venn diagram](C:/Users/zhang/OneDrive - California State University San Marcos/workspace/OrthoFinder/calc_protein_retrieval/comparison_results/run_2_detailed_comparison/venn_05_coccolith_vesicle_biogenesis_trafficking_and_membrane_remodeling.svg)

| Subset | Count | Top proteins | Relevance | Notes |
| --- | ---: | --- | --- | --- |
| Codex only | 2 | Putative rabgap/tbc domain-containing protein (1); Vesicle-trafficking protein SEC22b (1) | High | Codex-unique subset; strongly enriched for prompt-matching families; dominant positive terms: rab (1), vesicle (1) |
| deer_flow only | 6 | Sorting nexin/Vps5-like C-terminal domain-containing protein (5); Sorting nexin 1/Sorting nexin 2/Vacuolar protein sorting protein 5 (1) | High | deer_flow-unique subset; strongly enriched for prompt-matching families; dominant positive terms: sorting nexin (6) |
| Biomni only | 681 | PX domain-containing protein (138); ATP-grasp domain-containing protein (110); Phosphoinositide phospholipase C (EC 3.1.4.11) (109); Calponin-homology (CH) domain-containing protein (34); ADF-H domain-containing protein (26); ADP-ribosylation factor (21) | Low | Biomni-unique subset; is weakly aligned to the prompt; dominant positive terms: sec23 (32), ap-1 (5), rab (3); caution terms: px domain (138), atp-grasp (131), phosphoinositide phospholipase c (110), calponin-homology (34); this looks like query broadening rather than a calcification-focused expansion |
| Codex + deer_flow only | 184 | Rab-GAP TBC domain-containing protein (124); Rab GDP dissociation inhibitor (13); Beta-adaptin appendage C-terminal subdomain domain-containing protein (9); Small COPII coat GTPase SAR1 (8); Alpha adaptin ear domain protein (5); Rab proteins geranylgeranyltransferase component A (4) | High | paired support without Biomni; strongly enriched for prompt-matching families; dominant positive terms: rab (156), adaptin (20), copi (8), copii (8) |
| Codex + Biomni only | 58 | Adaptor protein complex 1 or 2 subunit beta (10); Adaptor protein complex 1 subunit gamma (8); Adaptor protein complex 1 subunit mu (5); Adaptor protein complex 2 subunit alpha (5); Adaptor protein complex 4 subunit mu (5); AP-2 complex subunit alpha (4) | Medium | paired support without deer_flow; strongly enriched for prompt-matching families; dominant positive terms: adaptor protein complex (54), ap-2 (4); these adaptor-complex proteins are relevant trafficking machinery even though deer_flow did not recover them here |
| deer_flow + Biomni only | 873 | Myosin motor domain-containing protein (237); Kinesin motor domain-containing protein (200); Kinesin light chain (106); Kinesin-like protein (75); Dynein heavy chain (25); Dynein heavy chain C-terminal domain-containing protein (23) | Low | paired expansion without Codex; has mixed relevance with a smaller calcification signal; dominant positive terms: myosin (245), vesicle (6); caution terms: kinesin (390), dynein (232) |
| All three | 350 | t-SNARE coiled-coil homology domain-containing protein (76); V-SNARE coiled-coil homology domain-containing protein (37); Dynamin-type G domain-containing protein (35); Clathrin light chain (21); Vesicle transport v-SNARE N-terminal domain-containing protein (21); Clathrin/coatomer adaptor adaptin-like N-terminal domain-containing protein (16) | High | cross-agent core; strongly enriched for prompt-matching families; dominant positive terms: snare (138), coatomer (67), dynamin (58), clathrin (57) |

## Signaling and gene-control regulators

- Dataset sizes: Codex = 597, deer_flow = 2460, Biomni = 1563
- Triple overlap: 285; Codex-only: 5; deer_flow-only: 1634; Biomni-only: 1044

![Venn diagram](C:/Users/zhang/OneDrive - California State University San Marcos/workspace/OrthoFinder/calc_protein_retrieval/comparison_results/run_2_detailed_comparison/venn_06_signaling_and_gene_control_regulators.svg)

| Subset | Count | Top proteins | Relevance | Notes |
| --- | ---: | --- | --- | --- |
| Codex only | 5 | Serine-threonine kinase receptor-associated protein (5) | High | Codex-unique subset; strongly enriched for prompt-matching families; dominant positive terms: kinase (5), receptor (5); this supports the earlier decision to prefer Codex for a tighter signaling set |
| deer_flow only | 1634 | EF-hand domain-containing protein (1174); non-specific serine/threonine protein kinase (EC 2.7.11.1) (407); Non-specific serine/threonine protein kinase (15); Serine/threonine-protein kinase (4); Serine/threonine-protein kinase RIO1 (EC 2.7.11.1) (Serine/threonine-protein kinase rio1) (4); Mitochondrial proton/calcium exchanger protein (Leucine zipper-EF-hand-containing transmembrane protein 1) (3) | Low-Medium | deer_flow-unique subset; strongly enriched for prompt-matching families; dominant positive terms: ef-hand (1181), kinase (443), serine/threonine (443); despite matching signaling keywords, this region is dominated by very broad EF-hand and nonspecific kinase expansions rather than tightly calcification-focused regulators |
| Biomni only | 1044 | Myb-like domain-containing protein (238); Cyclic nucleotide-binding domain-containing protein (229); Homeobox domain-containing protein (116); Histidine kinase/HSP90-like ATPase domain-containing protein (64); histidine kinase (EC 2.7.13.3) (57); Guanylate cyclase domain-containing protein (55) | Low | Biomni-unique subset; is weakly aligned to the prompt; dominant positive terms: kinase (212), receptor (7); caution terms: myb (271), cyclic nucleotide-binding (230), histidine kinase (135), homeobox (116); this looks like query broadening rather than a calcification-focused expansion |
| Codex + deer_flow only | 307 | Phosphoinositide phospholipase C (EC 3.1.4.11) (109); Calmodulin-lysine N-methyltransferase (80); Calmodulin (62); EF-hand domain-containing protein (52); PP2A regulatory subunit B'' EF-hand domain-containing protein (2); Calmodulin-like protein (1) | High | paired support without Biomni; strongly enriched for prompt-matching families; dominant positive terms: calmodulin (143), phosphoinositide phospholipase c (110), phospholipase c (110), ef-hand (54) |
| Codex + Biomni only | 0 |  | Low | No proteins fall into this region. |
| deer_flow + Biomni only | 234 | SAM domain-containing protein (157); Transcription factor CBF/NF-Y/archaeal histone domain-containing protein (27); General transcription factor IIH subunit 3 (7); Transcription factor IIIC subunit 5 HTH domain-containing protein (5); General transcription factor IIH subunit (4); General transcription factor IIH subunit 4 (4) | Low-Medium | paired expansion without Codex; contains many prompt-matching families but is less clean; dominant positive terms: sam domain (159); caution terms: transcription factor (75), general transcription factor (18) |
| All three | 285 | Calcineurin-like phosphoesterase domain-containing protein (239); 14-3-3 domain-containing protein (22); Phosphatidylinositol-specific phospholipase C X domain-containing protein (7); Phospholipase C (7); Calcium-dependent protein kinase (4); 14-3-3 protein (3) | High | cross-agent core; strongly enriched for prompt-matching families; dominant positive terms: calcineurin (239), 14-3-3 (25), phospholipase c (14), calcium-dependent protein kinase (4) |

