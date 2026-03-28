# Benchmarking Agentic Bioinformatics Systems for Complex Protein-Set Retrieval

This repository benchmarks three agentic AI systems on a deliberately difficult bioinformatics retrieval task: given a long natural-language prompt, retrieve large sets of calcification-related proteins from coccolithophores (haptophytes) from UniProt, partition them into biologically meaningful categories, and provide evidence for relevance.

The three systems evaluated here are:

1. [Codex app agents with Claude Scientific Skills](https://github.com/K-Dense-AI/claude-scientific-skills)
2. [Biomni Lab online](https://biomni.phylo.bio/)
3. [DeerFlow 2](https://github.com/bytedance/deer-flow) with default skills only

The benchmark uses the same prompt across two independent runs per system (`run_1` and `run_2`) and compares the resulting protein sets by category overlap, category composition, inferred calcification relevance, and within-system repeatability.

## Overview

```mermaid
flowchart LR
    accTitle: Repository Workflow Overview
    accDescr: The repository compares three AI systems on a coccolithophore calcification protein retrieval task, then derives overlap analyses, repeatability analyses, a balanced recommended set, and a manuscript.

    prompt["Benchmark prompt<br/>Complex functional retrieval from UniProt"]
    codex["Codex + Claude Scientific Skills"]
    biomni["Biomni Lab"]
    deer["DeerFlow 2"]
    raw["Saved agent outputs<br/>run_1 and run_2"]
    cmp["Category overlap and relevance analysis"]
    var["Repeated-run variance analysis"]
    set["Balanced recommended protein set"]
    paper["Manuscript and supplement"]

    prompt --> codex
    prompt --> biomni
    prompt --> deer
    codex --> raw
    biomni --> raw
    deer --> raw
    raw --> cmp
    raw --> var
    cmp --> set
    cmp --> paper
    var --> paper
    set --> paper
```

## Benchmark Task

The benchmark prompt asked each system to retrieve coccolithophore proteins related to calcification from UniProt and save them in separate FASTA files for at least six functional categories:

1. Inorganic-carbon acquisition and carbonate chemistry
2. Calcium delivery and proton / pH homeostasis
3. Organic matrix / crystal templating / adhesion
4. Matrix-polysaccharide biosynthesis and remodeling
5. Coccolith-vesicle biogenesis, trafficking, and membrane remodeling
6. Signaling and gene-control regulators

The task is intentionally challenging because it combines:

- complex natural-language functional definitions
- a nontrivial taxonomic scope restricted to coccolithophores
- broad literature-backed mechanistic reasoning
- a sensitivity versus specificity tradeoff
- evidence collation in addition to sequence retrieval

## Main Findings

- `Codex + Claude Scientific Skills` gave the best overall balance of sensitivity and specificity and was also the most repeatable across the two runs.
- `DeerFlow 2` was useful as a broad exploratory system and provided valuable additions in matrix/adhesion-related space, but it was less stable than Codex.
- `Biomni Lab` was the broadest and often most exhaustive retriever, but it also introduced the most low-specificity expansion and showed the highest run-to-run variance.
- The final balanced recommended set uses `Codex` as the backbone, with targeted supplementation from `DeerFlow` for the organic matrix / templating category.

Repeatability summary from `run_1` versus `run_2`:

| System | Mean category Jaccard | Micro-Jaccard | Interpretation |
| --- | ---: | ---: | --- |
| Codex + Skills | 0.982 | 0.974 | Highly stable |
| DeerFlow 2 | 0.795 | 0.571 | Moderate stability |
| Biomni Lab | 0.412 | 0.319 | High variance |

## Repository Layout

| Path | Contents |
| --- | --- |
| [`codex_results/`](codex_results/) | Raw outputs from Codex runs |
| [`Biomni_lab_output/`](Biomni_lab_output/) | Raw outputs from Biomni Lab runs |
| [`deer_flow_output/`](deer_flow_output/) | Raw outputs from DeerFlow 2 runs |
| [`comparison_results/run_2_detailed_comparison/`](comparison_results/run_2_detailed_comparison/) | Category-by-category overlap analysis, relevance evaluation, and Venn diagrams for the main comparison run |
| [`comparison_results/repeated_run_variance/`](comparison_results/repeated_run_variance/) | Within-system variance analysis across `run_1` and `run_2` |
| [`comparison_results/run_2_balanced_recommended_set/`](comparison_results/run_2_balanced_recommended_set/) | Final recommended FASTA sets and supporting tables |
| [`bioarxiv-paper/`](bioarxiv-paper/) | Manuscript, supplement, bibliography, and build scripts |
| [`docs/`](docs/) | Additional notes and project documentation |

## Start Here

If you want the fastest path through the repository, start with these files:

- Manuscript PDF: [`bioarxiv-paper/main.pdf`](bioarxiv-paper/main.pdf)
- Supplement PDF: [`bioarxiv-paper/supplement.pdf`](bioarxiv-paper/supplement.pdf)
- Main comparison report: [`comparison_results/run_2_detailed_comparison/report.md`](comparison_results/run_2_detailed_comparison/report.md)
- Repeatability report: [`comparison_results/repeated_run_variance/report.md`](comparison_results/repeated_run_variance/report.md)
- Recommended protein set: [`comparison_results/run_2_balanced_recommended_set/README.md`](comparison_results/run_2_balanced_recommended_set/README.md)

## Key Output Files

### Detailed comparison for the primary benchmark run

- [`comparison_results/run_2_detailed_comparison/report.md`](comparison_results/run_2_detailed_comparison/report.md)
- [`comparison_results/run_2_detailed_comparison/overlap_summary.tsv`](comparison_results/run_2_detailed_comparison/overlap_summary.tsv)
- [`comparison_results/run_2_detailed_comparison/relevance_summary.tsv`](comparison_results/run_2_detailed_comparison/relevance_summary.tsv)
- [`comparison_results/run_2_detailed_comparison/subset_members.tsv`](comparison_results/run_2_detailed_comparison/subset_members.tsv)
- [`comparison_results/run_2_detailed_comparison/venn_01_inorganic_carbon_acquisition_and_carbonate_chemistry.svg`](comparison_results/run_2_detailed_comparison/venn_01_inorganic_carbon_acquisition_and_carbonate_chemistry.svg)

### Repeated-run variance analysis

- [`comparison_results/repeated_run_variance/report.md`](comparison_results/repeated_run_variance/report.md)
- [`comparison_results/repeated_run_variance/system_summary.tsv`](comparison_results/repeated_run_variance/system_summary.tsv)
- [`comparison_results/repeated_run_variance/category_stability.tsv`](comparison_results/repeated_run_variance/category_stability.tsv)
- [`comparison_results/repeated_run_variance/subset_relevance.tsv`](comparison_results/repeated_run_variance/subset_relevance.tsv)
- [`comparison_results/repeated_run_variance/stability_heatmap.svg`](comparison_results/repeated_run_variance/stability_heatmap.svg)

### Balanced recommended protein set

- [`comparison_results/run_2_balanced_recommended_set/README.md`](comparison_results/run_2_balanced_recommended_set/README.md)
- [`comparison_results/run_2_balanced_recommended_set/01_inorganic_carbon_acquisition_and_carbonate_chemistry.fasta`](comparison_results/run_2_balanced_recommended_set/01_inorganic_carbon_acquisition_and_carbonate_chemistry.fasta)
- [`comparison_results/run_2_balanced_recommended_set/02_calcium_delivery_and_proton_pH_homeostasis.fasta`](comparison_results/run_2_balanced_recommended_set/02_calcium_delivery_and_proton_pH_homeostasis.fasta)
- [`comparison_results/run_2_balanced_recommended_set/03_organic_matrix_crystal_templating_and_adhesion.fasta`](comparison_results/run_2_balanced_recommended_set/03_organic_matrix_crystal_templating_and_adhesion.fasta)
- [`comparison_results/run_2_balanced_recommended_set/04_matrix_polysaccharide_biosynthesis_and_remodeling.fasta`](comparison_results/run_2_balanced_recommended_set/04_matrix_polysaccharide_biosynthesis_and_remodeling.fasta)
- [`comparison_results/run_2_balanced_recommended_set/05_coccolith_vesicle_biogenesis_trafficking_and_membrane_remodeling.fasta`](comparison_results/run_2_balanced_recommended_set/05_coccolith_vesicle_biogenesis_trafficking_and_membrane_remodeling.fasta)
- [`comparison_results/run_2_balanced_recommended_set/06_signaling_and_gene_control_regulators.fasta`](comparison_results/run_2_balanced_recommended_set/06_signaling_and_gene_control_regulators.fasta)

## Reproducing the Analysis

The repository already contains the saved agent outputs and derived analyses. If you want to regenerate the comparison summaries from the saved files, run the PowerShell scripts from the repository root:

```powershell
powershell -NoProfile -ExecutionPolicy Bypass -File comparison_results\run_2_detailed_comparison\generate_run2_detailed_comparison.ps1
powershell -NoProfile -ExecutionPolicy Bypass -File comparison_results\repeated_run_variance\generate_within_system_variance.ps1
powershell -NoProfile -ExecutionPolicy Bypass -File bioarxiv-paper\generate_supplement_tables.ps1
```

## Rebuilding the Manuscript

The manuscript sources live in [`bioarxiv-paper/`](bioarxiv-paper/). A working LaTeX installation such as MiKTeX is required.

From `bioarxiv-paper/`:

```powershell
pdflatex -interaction=nonstopmode -halt-on-error main.tex
bibtex main
pdflatex -interaction=nonstopmode -halt-on-error main.tex
pdflatex -interaction=nonstopmode -halt-on-error main.tex
pdflatex -interaction=nonstopmode -halt-on-error supplement.tex
pdflatex -interaction=nonstopmode -halt-on-error supplement.tex
```

Primary manuscript files:

- [`bioarxiv-paper/main.tex`](bioarxiv-paper/main.tex)
- [`bioarxiv-paper/references.bib`](bioarxiv-paper/references.bib)
- [`bioarxiv-paper/supplement.tex`](bioarxiv-paper/supplement.tex)

## Interpretation Notes

- The comparison is accession-based and uses the saved outputs produced by the three systems.
- The benchmark emphasizes biological usefulness of retrieved protein sets, not just raw retrieval breadth.
- The study evaluates overlap, inferred relevance, and repeatability, but it does not benchmark wall-clock latency, token usage, or monetary cost.
- The balanced recommendation is meant as a practical starting point for downstream comparative genomics or manual curation, not as a claim that every included accession is experimentally validated for calcification.

## Manuscript

The manuscript title is:

**Benchmarking Agentic Bioinformatics Systems for Complex Protein-Set Retrieval: A Coccolithophore Calcification Case Study**

Available files:

- PDF: [`bioarxiv-paper/main.pdf`](bioarxiv-paper/main.pdf)
- Supplement: [`bioarxiv-paper/supplement.pdf`](bioarxiv-paper/supplement.pdf)

## Citation

If you use this repository, cite the manuscript in this repository and reference the agent systems directly:

- Codex app agents with Claude Scientific Skills: [claude-scientific-skills](https://github.com/K-Dense-AI/claude-scientific-skills)
- Biomni Lab: [biomni.phylo.bio](https://biomni.phylo.bio/)
- DeerFlow 2: [bytedance/deer-flow](https://github.com/bytedance/deer-flow)

## Best Practices for Similar AI-Driven Bioinformatics Retrieval Tasks

- Use repeated runs when the task depends on broad natural-language functional interpretation.
- Separate retrieval breadth from biological specificity; both matter.
- Compare systems at the accession level and at the category-composition level.
- Keep raw outputs, intermediate summaries, and final curated sets in version control.
- Treat broad-signaling and low-complexity categories as especially vulnerable to false-positive expansion.
- Use a hybrid curation strategy when one system is precise and another is more exploratory.

