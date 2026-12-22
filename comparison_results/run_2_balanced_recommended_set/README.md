# Balanced recommended calcification-related protein set for run_2

This folder is the recommended balanced set after comparing:
- codex_results/run_2
- Biomni_lab_output/run_2
- deer_flow_output/run_2

Decision summary:
- 01 inorganic-carbon acquisition: use Codex as-is (140 proteins).
- 02 calcium delivery and proton/pH homeostasis: use Codex as-is (205 proteins).
- 03 organic matrix/crystal templating/adhesion: use a Codex + deer_flow hybrid (680 proteins).
  - Codex contributes pentapeptide-repeat and GPA/calcium-binding matrix candidates.
  - deer_flow contributes the prompt-explicit lectin/fibronectin/MAM/Sel1 adhesion-templating candidates.
  - Biomni was not used here because it adds broader EGF/TPR-heavy proteins without improving specificity.
- 04 matrix-polysaccharide biosynthesis/remodeling: use Codex as-is (290 proteins).
- 05 coccolith-vesicle biogenesis/trafficking/membrane remodeling: use Codex as-is (594 proteins).
- 06 signaling/gene-control regulators: use only the direct/strong Codex subset (161 proteins).
  - The inferential Codex tail and the broader deer_flow/Biomni signaling bins are too nonspecific for the requested balance.

Not recommended as the primary set:
- Biomni overall: much too broad for a balanced calcification-focused collection.
- deer_flow overall: useful for sensitivity and category 3 supplementation, but its own notes say the broad bins intentionally favor exhaustiveness and likely include false positives.

Traceability:
- For copied categories, the TSV files are Codex manifest subsets.
- For the hybrid category 3 and filtered category 6, the TSV files record accession, protein name, organism, source dataset, and a short source note.

Subcategory column (added 2026-09-25):
- Category 3 and 6 TSVs now include `matched_subqueries`, so every category can be grouped by subcategory.
- Category 6 values are the Codex subquery labels: `phospholipase_c_and_14_3_3` (149), `kinases_and_sam_regulators` (12).
- Category 3 values are harmonized across sources (the original label stays in `source_note`):
  - `pentapeptide_repeat_matrix_candidates` (280, Codex)
  - `lectin_domain_adhesion` (146), `fibronectin_domain_adhesion` (139), `mam_domain_adhesion` (78), `sel1_like_repeat_adhesion` (32): deer_flow matched terms, plus the 9 Codex `adhesion_and_templating_domains` hits split by domain name
  - `acidic_matrix_and_gpa` (3): Codex GPA/calcium-binding proteins
  - `coccolith_scale_associated_proteins` (2): CSAP-1 (F7IX65) and CSAP-2 (F1SWF0), manual additions from Biomni
- F7IX65 and F1SWF0 were already in the category 3 FASTA but missing from the TSV; their rows were added (source_dataset=biomni).

GO annotation (added 2026-09-25, folder go_annotation/):
- 605 accessions are still active in UniProtKB; the other 1,465 (most A0A7S transcriptome and R1 E. huxleyi entries) have been retired, so their GO was recovered from the last archived UniSave version. 128 entries without GO got InterPro2GO terms.
- subcategory_GO_terms.xlsx: About, Summary (coverage + caveats per subcategory), Selected_GO_terms (core / member_class / suggested), Candidate_GO_terms (all propagated terms with fold enrichment and p), Protein_GO (per-protein MF/BP/CC).
- Scripts: download_go_annotations.py, download_go_unisave.py (run locally; need internet), build_go_tables.py, select_go_terms.py.

GO-updated subcategories (added 2026-09-25):
- All six TSVs (and the matching sheets of biomineralization_proteins_selections.xlsx) have a new column `go_updated_subcategory`, right after `matched_subqueries`; all other columns are unchanged.
- Rules: go_annotation/classify_subcategories.py. First matching rule per original subcategory; evidence GO (propagated) > InterPro > protein name; no informative evidence = original label kept.
- Off-target proteins (80) were resolved by go_annotation/finalize_assignments.py; see "Moves" below.
- Per-protein evidence: go_annotation/updated_subcategory_assignments.tsv and the Updated_subcategories / Subcategory_changes sheets of go_annotation/subcategory_GO_terms.xlsx.

Moves and assignment confidence (added 2026-09-25):
- 49 proteins moved between categories, 19 moved out to excluded_offtarget_proteins.tsv/.fasta (14 P5-ATPases, 5 STRAP WD40 proteins), 12 relabeled in place. Full log: go_annotation/moves_log.tsv (also the moves_log sheet of the workbook).
- Current counts: 01 = 140, 02 = 170, 03 = 652, 04 = 316, 05 = 617, 06 = 156, excluded = 19 (total 2,070).
- New TSV columns after go_updated_subcategory: assignment_confidence (high / medium / low), assignment_basis (GO term, InterPro, protein name, literature, or 'unchanged'), moved_from (source category, blank if not moved).
- Moved rows keep their original matched_subqueries; in the 15-column tables matched_queries notes the move and evidence_tiers = go_reassigned.
- Pre-move copies of the six TSV/FASTA pairs: go_annotation/premove_snapshot/.
- Summary report: GO_annotation_and_subcategory_report.docx.

Subcategory merges (added 2026-09-25):
- go_annotation/merge_subcategories.py merged small subcategories whose proteins share naming and InterPro/GO with a larger one (differences only from an accessory domain or a generic/CC term): 60 -> 46 subcategories, 85 proteins relabeled. Log: go_annotation/merges_log.tsv (also merges_log sheet).
- Examples: mam_domain_peptidase / mam_domain_actin_associated / mam_tir_signaling -> mam_domain_adhesion; coat_and_exocytosis_factors;snare_rab_and_ap2 and snare_rab_and_ap2 -> ap_adaptor_complex_other; coat_and_exocytosis_factors -> copi_coat; rab_gdi + rab_geranylgeranyltransferase -> rab_gdi_rep; v_atpase_subunit + v_atpase_assembly_factor -> v_atpase; myosin_motor + filamin_actin_crosslinker -> actin_cytoskeleton_linked.
- Also corrected: 2 SUEL-type lectins moved from l_type_lectin_cargo_receptor to lectin_domain_adhesion (name-rule bug, fixed in classify_subcategories.py).
- Pipeline order: ... finalize_assignments.py -> merge_subcategories.py -> refresh_workbooks.py (re-running finalize resets labels, so re-run merge afterwards).

Subcategory review (added 2026-11-09):
- go_annotation/review_subcategories.py combined subcategories that held the same protein family under two labels and split subcategories that mixed unrelated families: 46 -> 65 subcategories, 905 proteins relabeled, 15 moved between categories, none removed (total stays 2,051 + 19 excluded). The six categories are unchanged.
- Evidence: InterPro family entries first; for P-type ATPases, adaptor (AP) complexes and dynamins, BLASTP of the whole set against 84 Swiss-Prot reference proteins (go_annotation/review_blast/); protein name only when both are missing or ambiguous. Per-protein log with evidence and reason: go_annotation/review_log.tsv (also the review_log sheets of both workbooks). The assignment_basis column keeps the earlier basis and adds "review: ... (was <old label>)".
- Current counts: 01 = 140, 02 = 169, 03 = 638, 04 = 320, 05 = 628, 06 = 156.
- Combined:
  - 04 glucan_degrading_glycosidase + the GH5 members of glycoside_hydrolase_other -> gh5_glycoside_hydrolase (76). Both were GH5 proteins separated only by which generic GO term they carried. glycoside_hydrolase_other (10) now holds GH2, GH30, GH78, GH79, Asl1-like and arabinofuranosidase.
  - 04 glycosyltransferase_polysaccharide_candidate + glycosyltransferases_and_sulfotransferases -> re-split by CAZy family: gt2_family_glycosyltransferase (132), gt8_family_glycosyltransferase (11), glycosyltransferase_other_family (8). The two old labels held the same GT2/GT8 proteins and differed only in whether a generic GO term was present (that difference is already in assignment_confidence).
  - 02 p_type_ca_atpase + na_k_atpase + p_type_atpase_unclassified and 05 ap2_adaptor_complex + ap_adaptor_complex_other were pooled and re-partitioned (see splits).
- Split:
  - 01 carbonic_anhydrase -> alpha (37), beta (39), gamma (10), delta (2): four unrelated enzyme families.
  - 01 slc4_bicarbonate_anion_exchanger (48) -> 4 name-only proteins set aside as bicarbonate_transporter_like_unverified (no SLC4 InterPro entry and no BLASTP similarity to any SLC4 protein in the set; they had been merged in on name alone).
  - 02 P-type ATPases -> p2a_serca_type_ca_atpase (20), p2b_pmca_type_ca_atpase (8), p3a_h_atpase_like (5), na_k_atpase (1), p1b_heavy_metal_atpase (8), tmem94_p_type_like (4), p_type_atpase_unclassified (14). Only 1 of the 7 former na_k_atpase proteins is closest to Na+/K+-ATPase; the Na+/K+ GO term came from a broad PANTHER family.
  - 02 na_ca_exchangers (14 unresolved) -> ccx_cation_ca_exchanger (11, IPR051359), 2 to nckx_slc24_exchanger, 1 left unresolved.
  - 03 lectin_domain_adhesion -> c_type_lectin_domain_adhesion (107) and other_lectin_domain_adhesion (24: ricin B, jacalin, SUEL, bulb).
  - 03 fibronectin_domain_adhesion -> fibronectin_type_iii_domain_adhesion (101) and fibronectin_type_ii_domain_adhesion (11).
  - 03 pentapeptide_repeat_matrix_candidates (269) -> 11 set aside as pentapeptide_repeat_thylakoid_lumen_like (IPR044213).
  - 05 adaptor complexes -> ap1_adaptor_complex (16), ap2_adaptor_complex (29), ap4_adaptor_complex (31), ap1_ap2_beta_adaptin (16, the beta subunit shared by AP-1 and AP-2), ap_adaptor_complex_other (9). 20 AP-2 subunits had been sitting in the "other" group.
  - 05 dynamin (41) -> ehd_dynamin_like_atpase (10) and plastid_dynamin_arc5_fzl (7) split off.
  - 05 snare -> q_snare_t_snare (117) and r_snare_v_snare (38). The 21 "Vesicle transport v-SNARE N-terminal domain" proteins are Vti1-type Qb-SNAREs and are in the Q group.
- Moved between categories: 10 l_type_lectin_cargo_receptor 03 -> 05 (ER-Golgi cargo receptors); 3 GH78 alpha-L-rhamnosidases and 1 GH3 fragment 03 -> 04; 1 P4-ATPase fragment 02 -> 05.
- Off-target candidates kept in place but labeled (all low confidence), for a decision on exclusion: p1b_heavy_metal_atpase (8), tmem94_p_type_like (4), plastid_dynamin_arc5_fzl (7), pentapeptide_repeat_thylakoid_lumen_like (11), bicarbonate_transporter_like_unverified (4).
- Reviewed and left unchanged: all of category 06; slc4, cax, nckx, ncx, v_atpase, hv1 (single protein), mam, sel1, acidic_matrix_and_gpa, coccolith_scale_associated_proteins, gh3, n_glycan_processing, protein N-/O-glycosylation GTs, sulfatase, sulfotransferase, clathrin, copi_coat, copii_sar1_gtpase, rab_gap, rab_gdi_rep, rab_gtpase, actin_cytoskeleton_linked, p4_atpase_lipid_flippase.
- Pipeline order is now: ... finalize_assignments.py -> merge_subcategories.py -> review_subcategories.py -> refresh_workbooks.py. Pre-review copies: go_annotation/prereview_snapshot/.
- GO_annotation_and_subcategory_report.docx predates this review and still describes the 46-subcategory scheme.

Final protein sets (added 2026-12-21):
- Two sets were built from the reviewed files. Use these for analysis; the six category files above are their input and still contain duplicates, off-target proteins and the pre-merge subcategory names.
  - Haptophyte set: 1,641 proteins, 67 subcategories (01 = 122, 02 = 152, 03 = 472, 04 = 242, 05 = 524, 06 = 129).
  - Comparison set from other species: 1,552 proteins, 35 subcategories (01 = 402, 02 = 779, 03 = 301, 04 = 0, 05 = 7, 06 = 63). 29 subcategories are shared with the haptophyte set.
- All assignments are predictions from sequence and annotation. Membership does not show a role in calcification.

Haptophyte set files:
- calcification_proteins_categories.tsv and calcification_proteins_final.fasta: the 1,641 proteins, in the same order.
- removed_duplicates.tsv: 422 E. huxleyi CCMP1516 entries removed because an identical sequence from the same strain was kept. 11 of the kept entries were later removed as off-target.
- haptophyte_candidates.tsv: 364 haptophyte proteins with a strong or possible evidence level. The 39 strong E. huxleyi ones are already in the set; the other 325 are for review only.

How the haptophyte set was made:
- Started from the 2,051 proteins in biomineralization_proteins_selections.updated.xlsx (same rows as the category files). The review changed 27 assignments.
- Removed 422 duplicates, then 27 off-target proteins (heavy-metal ATPases, TMEM94-like ATPases, plastid dynamins, thylakoid-lumen-like pentapeptide proteins, unverified bicarbonate transporter-like proteins and one unverified syntaxin-binding-like protein), leaving 1,602.
- Added 39 E. huxleyi proteins from a second UniProt search by Pfam and PANTHER markers for families the first search missed: iota carbonic anhydrase, calcium channels, GDT1, TMBIM and others. They have an evidence level, not an assignment_confidence.

Comparison set files:
- new.csv and new.fasta: the 2,722 source proteins. The list was labeled 01, 02 or 03 only, so the empty category 04 and small 05 and 06 counts reflect how it was collected, not biology.
- new_removed_duplicates.tsv (15) and new_removed_offtarget.tsv (611): removed proteins; the second gives a reason for each.
- new_proteins_categories.tsv, new_proteins_evidence.tsv and new_proteins_dedup.fasta: the 2,096 proteins left, in 52 subcategories.
- new_proteins_filtered_categories.tsv, new_proteins_filtered_evidence.tsv and new_proteins_filtered.fasta: the 1,552 proteins of the final comparison set. 16 subcategories (544 proteins) of little use for studying haptophytes were left out, mostly animal shell, skeleton and bone matrix families.

Subcategory merges in the final sets:
- cdpk_calcium_dependent_kinase + ca_calmodulin_kinase_and_phosphatase -> ca_dependent_kinase_and_phosphatase (CaK-PP).
- protein_n_glycosylation_gt + n_glycan_processing -> protein_n_glycosylation (N-glyc).
- na_ca_exchangers -> other_ca_transport_protein (CaT-other).
- Applied to calcification_proteins_categories.tsv, haptophyte_candidates.tsv and the new_proteins_filtered_* tables. The 2,096-protein files and the six category files keep the earlier names.

Scripts: scripts/ holds the scripts used to build the final sets; scripts/README.md gives the order and the setup.
Not in the repository: the go_annotation/ folder (excluded by .gitignore), which some of the scripts need.
