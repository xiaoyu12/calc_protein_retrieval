# Agent Comparison Paper Implementation Plan

> **For Claude:** REQUIRED SUB-SKILL: Use superpowers:executing-plans to implement this plan task-by-task.

**Goal:** Draft a complete bioRxiv-style manuscript comparing Codex plus Claude Scientific Skills, Biomni Lab, and Deer-flow 2 on a complex protein-retrieval task in coccolithophore calcification.

**Architecture:** Reuse the `bioarxiv-paper` LaTeX template as the base manuscript, replace the placeholder sections with a full paper, and ground the narrative in the local accession-level comparison already generated under `comparison_results/run_2_detailed_comparison`. Add a compact set of publication-quality figures and summary tables, then replace the stub bibliography with a curated `references.bib` drawn from official product pages, repositories, and primary biological literature.

**Tech Stack:** LaTeX, BibTeX, local comparison TSV/SVG artifacts, web research from official sites and primary papers

---

### Task 1: Gather manuscript inputs

**Files:**
- Read: `bioarxiv-paper/main.tex`
- Read: `bioarxiv-paper/references.bib`
- Read: `comparison_results/run_2_detailed_comparison/report.md`
- Read: `comparison_results/run_2_detailed_comparison/overlap_summary.tsv`
- Read: `comparison_results/run_2_detailed_comparison/relevance_summary.tsv`

**Step 1:** Inspect the existing template and identify which placeholder sections to replace.

**Step 2:** Extract the category-level findings that will anchor the Results section.

### Task 2: Collect citations

**Files:**
- Modify: `bioarxiv-paper/references.bib`

**Step 1:** Gather official-source citations for Codex, Claude Scientific Skills, Biomni, and Deer-flow.

**Step 2:** Gather the core biological papers needed to justify the benchmark task.

### Task 3: Create figures and tables

**Files:**
- Create: `bioarxiv-paper/figures/*`
- Modify: `bioarxiv-paper/main.tex`

**Step 1:** Add at least one quantitative figure summarizing retrieval counts and one figure or schematic for the workflow or comparison framing.

**Step 2:** Add concise tables summarizing agent features and category-level comparison outcomes.

### Task 4: Rewrite the manuscript

**Files:**
- Modify: `bioarxiv-paper/main.tex`

**Step 1:** Replace the placeholder title, abstract, and section text with a complete manuscript.

**Step 2:** Include Introduction, Methods, Results, Discussion, Conclusion, best-practice recommendations, and end-matter sections.

### Task 5: Verify compilation inputs

**Files:**
- Read: `bioarxiv-paper/main.tex`
- Read: `bioarxiv-paper/references.bib`

**Step 1:** Check that the LaTeX file references the new figures and bibliography consistently.

**Step 2:** Run a fresh compilation command if available and report the actual status.
