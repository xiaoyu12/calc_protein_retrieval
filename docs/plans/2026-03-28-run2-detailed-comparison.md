# Run 2 Detailed Comparison Implementation Plan

> **For Claude:** REQUIRED SUB-SKILL: Use superpowers:executing-plans to implement this plan task-by-task.

**Goal:** Compare the three `run_2` calcification-protein outputs category by category, compute accession-level overlaps and differences, generate Venn diagrams, and assess the biological relevance of each overlap subset.

**Architecture:** Read the existing TSV or CSV metadata for each dataset, normalize them into category-specific accession sets, compute 3-way Venn regions for each category, then summarize representative proteins and relevance scores for each region. Save diagrams as SVG and write a markdown report that links to the diagrams and explains which subsets are likely calcification-enriched versus generic or over-broad.

**Tech Stack:** PowerShell, TSV/CSV parsing, SVG generation, markdown reporting

---

### Task 1: Normalize category inputs

**Files:**
- Read: `codex_results/run_2/manifest.tsv`
- Read: `deer_flow_output/run_2/*.tsv`
- Read: `Biomni_lab_output/run_2/coccolithophore_calcification_proteins.csv`

**Step 1:** Map the six shared biological categories across the three datasets.

**Step 2:** Extract per-category accession sets plus representative protein names and organisms.

### Task 2: Compute overlap regions

**Files:**
- Create: `comparison_results/run_2_detailed_comparison/overlap_summary.tsv`
- Create: `comparison_results/run_2_detailed_comparison/subset_members.tsv`

**Step 1:** For each category, compute the seven standard 3-set Venn regions.

**Step 2:** Record accession counts and source membership for each region.

### Task 3: Generate diagrams

**Files:**
- Create: `comparison_results/run_2_detailed_comparison/venn_*.svg`

**Step 1:** Render one static SVG Venn diagram per category using the region counts.

**Step 2:** Label each diagram with the dataset names and subset sizes.

### Task 4: Evaluate biological relevance

**Files:**
- Create: `comparison_results/run_2_detailed_comparison/relevance_summary.tsv`

**Step 1:** Summarize top protein families in each region.

**Step 2:** Assign a qualitative relevance judgment for each region based on prompt-fit, family specificity, and known over-broad patterns.

### Task 5: Write the report

**Files:**
- Create: `comparison_results/run_2_detailed_comparison/report.md`

**Step 1:** Summarize the key findings for each category.

**Step 2:** Embed the Venn diagrams and interpret shared versus unique subsets.

**Step 3:** State where each dataset is most informative and where it becomes too broad.
