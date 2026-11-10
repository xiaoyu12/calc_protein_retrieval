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
