# Repeated-run Within-system Variance Analysis

This report compares `run_1` and `run_2` within each agent system across the six shared calcification categories. All comparisons are based on normalized UniProt accession sets parsed directly from the exported FASTA files.

## Codex + Skills

| Category | Run 1 | Run 2 | Shared | Union | Jaccard | Run1 recovery | Run2 recovery |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| C1 | 138 | 140 | 138 | 140 | 0.986 | 100.0% | 98.6% |
| C2 | 205 | 205 | 205 | 205 | 1.000 | 100.0% | 100.0% |
| C3 | 292 | 292 | 292 | 292 | 1.000 | 100.0% | 100.0% |
| C4 | 290 | 290 | 290 | 290 | 1.000 | 100.0% | 100.0% |
| C5 | 540 | 594 | 540 | 594 | 0.909 | 100.0% | 90.9% |
| C6 | 597 | 597 | 597 | 597 | 1.000 | 100.0% | 100.0% |

- Mean category Jaccard: 0.982
- Micro Jaccard across all category-accession pairs: 0.974
- Most stable categories: C2, C3
- Most variable categories: C5, C1
- Run-specific proteins in High or Medium relevance subsets: 100.0% (56/56)

## Biomni

| Category | Run 1 | Run 2 | Shared | Union | Jaccard | Run1 recovery | Run2 recovery |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| C1 | 217 | 182 | 180 | 219 | 0.822 | 82.9% | 98.9% |
| C2 | 915 | 1437 | 335 | 2017 | 0.166 | 36.6% | 23.3% |
| C3 | 1714 | 707 | 696 | 1725 | 0.403 | 40.6% | 98.4% |
| C4 | 4905 | 2901 | 2822 | 4984 | 0.566 | 57.5% | 97.3% |
| C5 | 3206 | 1962 | 1419 | 3749 | 0.379 | 44.3% | 72.3% |
| C6 | 7241 | 1563 | 1059 | 7745 | 0.137 | 14.6% | 67.8% |

- Mean category Jaccard: 0.412
- Micro Jaccard across all category-accession pairs: 0.319
- Most stable categories: C1, C4
- Most variable categories: C6, C2
- Run-specific proteins in High or Medium relevance subsets: 0.0% (0/13928)

## DeerFlow 2

| Category | Run 1 | Run 2 | Shared | Union | Jaccard | Run1 recovery | Run2 recovery |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| C1 | 131 | 131 | 131 | 131 | 1.000 | 100.0% | 100.0% |
| C2 | 179 | 177 | 174 | 182 | 0.956 | 97.2% | 98.3% |
| C3 | 461 | 398 | 394 | 465 | 0.847 | 85.5% | 99.0% |
| C4 | 1689 | 1676 | 1455 | 1910 | 0.762 | 86.1% | 86.8% |
| C5 | 1636 | 1413 | 1372 | 1677 | 0.818 | 83.9% | 97.1% |
| C6 | 5449 | 2460 | 2214 | 5695 | 0.389 | 40.6% | 90.0% |

- Mean category Jaccard: 0.795
- Micro Jaccard across all category-accession pairs: 0.571
- Most stable categories: C1, C2
- Most variable categories: C6, C4
- Run-specific proteins in High or Medium relevance subsets: 11.9% (515/4320)

## Key takeaways

- Highest repeated-run stability by mean category Jaccard: Codex + Skills (0.982)
- Lowest repeated-run stability by mean category Jaccard: Biomni (0.412)
- See system_summary.tsv for aggregate metrics and category_stability.tsv for category-level Jaccard values.
