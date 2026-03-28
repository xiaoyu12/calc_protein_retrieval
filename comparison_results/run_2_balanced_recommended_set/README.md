# Balanced recommended calcification-related protein set for run_2

This folder is the recommended balanced set after comparing:
- codex_results/run_2
- Biomni_lab_output/run_2
- deer_flow_output/run_2

Decision summary:
- 01 inorganic-carbon acquisition: use Codex as-is (140 proteins).
- 02 calcium delivery and proton/pH homeostasis: use Codex as-is (205 proteins).
- 03 organic matrix/crystal templating/adhesion: use a Codex + deer_flow hybrid (678 proteins).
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
