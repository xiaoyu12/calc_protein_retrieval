$ErrorActionPreference = "Stop"

$base = "C:\Users\zhang\OneDrive - California State University San Marcos\workspace\OrthoFinder\calc_protein_retrieval"
$outDir = Join-Path $base "comparison_results\repeated_run_variance"
New-Item -ItemType Directory -Force -Path $outDir | Out-Null

$categoryConfigs = @(
    @{
        Slug = "01_inorganic_carbon_acquisition_and_carbonate_chemistry"
        Short = "C1"
        Title = "Inorganic-carbon acquisition and carbonate chemistry"
        Positive = @("bicarbonate", "carbonic anhydrase", "hco3", "anion exchanger", "solute carrier family 4", "solute carrier family 26")
        Caution = @("formate", "nitrite", "sulfate transporter", "aquaporin", "major intrinsic protein")
    },
    @{
        Slug = "02_calcium_delivery_and_proton_pH_homeostasis"
        Short = "C2"
        Title = "Calcium delivery and proton or pH homeostasis"
        Positive = @("calcium", "cation/h+", "cation exchanger", "sodium/calcium", "calcium-transporting atpase", "cation-transporting p-type atpase", "p-type atpase", "v-type proton atpase", "vacuolar h+", "hydrogen channel", "proton channel", "vma22")
        Caution = @("ef-hand", "calmodulin-lysine", "calmodulin", "calreticulin", "calnexin", "atp synthase", "f-atpase", "plasma membrane atpase", "ion transport domain")
    },
    @{
        Slug = "03_organic_matrix_crystal_templating_and_adhesion"
        Short = "C3"
        Title = "Organic matrix, crystal templating, and adhesion proteins"
        Positive = @("pentapeptide", "lectin", "fibronectin", "mam", "sel1", "calcium binding", "gpa", "matrix", "acidic", "adhesion", "polysacharide-associated")
        Caution = @("egf-like", "tetratricopeptide", "tpr", "von willebrand")
    },
    @{
        Slug = "04_matrix_polysaccharide_biosynthesis_and_remodeling"
        Short = "C4"
        Title = "Matrix-polysaccharide biosynthesis and remodeling"
        Positive = @("glycosyltransferase", "sulfotransferase", "sulfatase", "glycoside hydrolase", "glycosyl hydrolase", "mannosidase", "xylosyltransferase", "fucosyltransferase", "galactosyltransferase", "glucuronosyltransferase", "glucosyltransferase", "polysaccharide", "carbohydrate esterase", "deacetylase")
        Caution = @("adp-ribosyltransferase", "poly [adp-ribose]", "uncharacterized", "protein-tyrosine sulfotransferase", "parp")
    },
    @{
        Slug = "05_coccolith_vesicle_biogenesis_trafficking_and_membrane_remodeling"
        Short = "C5"
        Title = "Coccolith-vesicle biogenesis, trafficking, and membrane remodeling"
        Positive = @("snare", "syntaxin", "synaptobrevin", "vesicle", "rab", "clathrin", "coatomer", "adaptin", "adaptor protein complex", "ap-1", "ap-2", "exocyst", "dynamin", "sorting nexin", "copi", "copii", "sar1", "sec23", "myosin")
        Caution = @("atp-grasp", "phosphoinositide phospholipase c", "px domain", "adf-h", "calponin-homology", "kinesin", "dynein")
    },
    @{
        Slug = "06_signaling_and_gene_control_regulators"
        Short = "C6"
        Title = "Signaling and gene-control regulators"
        Positive = @("phospholipase c", "phosphoinositide phospholipase c", "14-3-3", "sam domain", "calcineurin", "calcium-dependent protein kinase", "receptor-like kinase", "receptor-associated")
        Caution = @("myb", "homeobox", "gata", "bzip", "histidine kinase", "cyclic nucleotide-binding", "guanylate cyclase", "general transcription factor", "transcription factor", "ef-hand", "protein kinase domain", "non-specific serine/threonine", "serine/threonine-protein kinase")
    }
)

$agentConfigs = @(
    @{
        Key = "codex"
        Label = "Codex + Skills"
        Run1 = @{
            "01_inorganic_carbon_acquisition_and_carbonate_chemistry" = "codex_results\run_1\01_inorganic_carbon_acquisition_and_carbonate_chemistry.fasta"
            "02_calcium_delivery_and_proton_pH_homeostasis" = "codex_results\run_1\02_calcium_delivery_and_proton_pH_homeostasis.fasta"
            "03_organic_matrix_crystal_templating_and_adhesion" = "codex_results\run_1\03_organic_matrix_crystal_templating_and_adhesion.fasta"
            "04_matrix_polysaccharide_biosynthesis_and_remodeling" = "codex_results\run_1\04_matrix_polysaccharide_biosynthesis_and_remodeling.fasta"
            "05_coccolith_vesicle_biogenesis_trafficking_and_membrane_remodeling" = "codex_results\run_1\05_coccolith_vesicle_biogenesis_trafficking_and_membrane_remodeling.fasta"
            "06_signaling_and_gene_control_regulators" = "codex_results\run_1\06_signaling_and_gene_control_regulators.fasta"
        }
        Run2 = @{
            "01_inorganic_carbon_acquisition_and_carbonate_chemistry" = "codex_results\run_2\01_inorganic_carbon_acquisition_and_carbonate_chemistry.fasta"
            "02_calcium_delivery_and_proton_pH_homeostasis" = "codex_results\run_2\02_calcium_delivery_and_proton_pH_homeostasis.fasta"
            "03_organic_matrix_crystal_templating_and_adhesion" = "codex_results\run_2\03_organic_matrix_crystal_templating_and_adhesion.fasta"
            "04_matrix_polysaccharide_biosynthesis_and_remodeling" = "codex_results\run_2\04_matrix_polysaccharide_biosynthesis_and_remodeling.fasta"
            "05_coccolith_vesicle_biogenesis_trafficking_and_membrane_remodeling" = "codex_results\run_2\05_coccolith_vesicle_biogenesis_trafficking_and_membrane_remodeling.fasta"
            "06_signaling_and_gene_control_regulators" = "codex_results\run_2\06_signaling_and_gene_control_regulators.fasta"
        }
    },
    @{
        Key = "biomni"
        Label = "Biomni"
        Run1 = @{
            "01_inorganic_carbon_acquisition_and_carbonate_chemistry" = "Biomni_lab_output\run_1\deduplicated\cat1_inorganic_carbon_acquisition_dedup.fasta"
            "02_calcium_delivery_and_proton_pH_homeostasis" = "Biomni_lab_output\run_1\deduplicated\cat2_calcium_delivery_pH_homeostasis_dedup.fasta"
            "03_organic_matrix_crystal_templating_and_adhesion" = "Biomni_lab_output\run_1\deduplicated\cat3_organic_matrix_templating_dedup.fasta"
            "04_matrix_polysaccharide_biosynthesis_and_remodeling" = "Biomni_lab_output\run_1\deduplicated\cat4_polysaccharide_biosynthesis_dedup.fasta"
            "05_coccolith_vesicle_biogenesis_trafficking_and_membrane_remodeling" = "Biomni_lab_output\run_1\deduplicated\cat5_vesicle_trafficking_dedup.fasta"
            "06_signaling_and_gene_control_regulators" = "Biomni_lab_output\run_1\deduplicated\cat6_signaling_gene_control_dedup.fasta"
        }
        Run2 = @{
            "01_inorganic_carbon_acquisition_and_carbonate_chemistry" = "Biomni_lab_output\run_2\cat1_inorganic_carbon_acquisition.fasta"
            "02_calcium_delivery_and_proton_pH_homeostasis" = "Biomni_lab_output\run_2\cat2_calcium_delivery_pH_homeostasis.fasta"
            "03_organic_matrix_crystal_templating_and_adhesion" = "Biomni_lab_output\run_2\cat3_organic_matrix_crystal_templating.fasta"
            "04_matrix_polysaccharide_biosynthesis_and_remodeling" = "Biomni_lab_output\run_2\cat4_polysaccharide_biosynthesis_remodeling.fasta"
            "05_coccolith_vesicle_biogenesis_trafficking_and_membrane_remodeling" = "Biomni_lab_output\run_2\cat5_vesicle_biogenesis_trafficking.fasta"
            "06_signaling_and_gene_control_regulators" = "Biomni_lab_output\run_2\cat6_signaling_gene_control.fasta"
        }
    },
    @{
        Key = "deer_flow"
        Label = "DeerFlow 2"
        Run1 = @{
            "01_inorganic_carbon_acquisition_and_carbonate_chemistry" = "deer_flow_output\run_1\01_inorganic_carbon_acquisition_and_carbonate_chemistry.fasta"
            "02_calcium_delivery_and_proton_pH_homeostasis" = "deer_flow_output\run_1\02_calcium_delivery_and_proton_pH_homeostasis.fasta"
            "03_organic_matrix_crystal_templating_and_adhesion" = "deer_flow_output\run_1\03_organic_matrix_crystal_templating_adhesion.fasta"
            "04_matrix_polysaccharide_biosynthesis_and_remodeling" = "deer_flow_output\run_1\04_matrix_polysaccharide_biosynthesis_and_remodeling.fasta"
            "05_coccolith_vesicle_biogenesis_trafficking_and_membrane_remodeling" = "deer_flow_output\run_1\05_coccolith_vesicle_biogenesis_trafficking_and_membrane_remodeling.fasta"
            "06_signaling_and_gene_control_regulators" = "deer_flow_output\run_1\06_signaling_and_gene_control_regulators.fasta"
        }
        Run2 = @{
            "01_inorganic_carbon_acquisition_and_carbonate_chemistry" = "deer_flow_output\run_2\01_inorganic_carbon_acquisition_and_carbonate_chemistry.fasta"
            "02_calcium_delivery_and_proton_pH_homeostasis" = "deer_flow_output\run_2\02_calcium_delivery_and_proton_pH_homeostasis.fasta"
            "03_organic_matrix_crystal_templating_and_adhesion" = "deer_flow_output\run_2\03_organic_matrix_crystal_templating_and_adhesion.fasta"
            "04_matrix_polysaccharide_biosynthesis_and_remodeling" = "deer_flow_output\run_2\04_matrix_polysaccharide_biosynthesis_and_remodeling.fasta"
            "05_coccolith_vesicle_biogenesis_trafficking_and_membrane_remodeling" = "deer_flow_output\run_2\05_coccolith_vesicle_biogenesis_trafficking_and_membrane_remodeling.fasta"
            "06_signaling_and_gene_control_regulators" = "deer_flow_output\run_2\06_signaling_and_gene_control_regulators.fasta"
        }
    }
)

$subsetOrder = @("run_1_only", "shared", "run_2_only")
$subsetLabels = @{
    run_1_only = "Run 1 only"
    shared = "Shared"
    run_2_only = "Run 2 only"
}

function Get-FastaRecords {
    param([string]$Path)

    $fullPath = Join-Path $base $Path
    if (-not (Test-Path $fullPath)) {
        throw "Missing FASTA file: $fullPath"
    }

    $records = @{}
    Get-Content $fullPath | ForEach-Object {
        if (-not $_.StartsWith(">")) { return }

        $line = $_.Trim()
        $match = [regex]::Match($line, '^>\w+\|(?<acc>[^|]+)\|[^ ]+\s+(?<name>.+?)\s+OS=')
        if ($match.Success) {
            $accession = $match.Groups["acc"].Value
            $proteinName = $match.Groups["name"].Value
        } else {
            $headerToken = ($line.Substring(1) -split '\s+')[0]
            if ($headerToken.Contains("|")) {
                $parts = $headerToken -split '\|'
                $accession = if ($parts.Length -ge 2) { $parts[1] } else { $parts[0] }
            } else {
                $accession = $headerToken
            }
            $proteinName = ""
        }

        if (-not $records.ContainsKey($accession)) {
            $records[$accession] = $proteinName
        }
    }

    return $records
}

function Get-KeywordMatches {
    param(
        [string]$Text,
        [string[]]$Keywords
    )

    if (-not $Text) {
        return @()
    }

    $hits = New-Object System.Collections.ArrayList
    foreach ($keyword in $Keywords) {
        if ($Text.ToLowerInvariant().Contains($keyword.ToLowerInvariant())) {
            [void]$hits.Add([string]$keyword)
        }
    }
    return @($hits)
}

function Get-RelevanceLabel {
    param(
        [double]$PositiveFraction,
        [double]$CautionFraction
    )

    if ($PositiveFraction -ge 0.75 -and $CautionFraction -le 0.10) { return "High" }
    if ($PositiveFraction -ge 0.45 -and $CautionFraction -le 0.25) { return "Medium" }
    if ($PositiveFraction -ge 0.25 -and $CautionFraction -le 0.40) { return "Low-Medium" }
    return "Low"
}

function Get-AssessmentNote {
    param(
        [string]$Subset,
        [int]$Count,
        [double]$PositiveFraction,
        [double]$CautionFraction,
        [string]$TopPositiveKeywords,
        [string]$TopCautionKeywords
    )

    if ($Count -eq 0) {
        return "No proteins fall into this subset."
    }

    $parts = New-Object System.Collections.Generic.List[string]
    switch ($Subset) {
        "shared" { [void]$parts.Add("stable cross-run core") }
        "run_1_only" { [void]$parts.Add("run-1-specific expansion") }
        default { [void]$parts.Add("run-2-specific expansion") }
    }

    if ($PositiveFraction -ge 0.75) {
        [void]$parts.Add("strongly enriched for prompt-matching families")
    } elseif ($PositiveFraction -ge 0.45) {
        [void]$parts.Add("contains many prompt-matching families but is less clean")
    } elseif ($PositiveFraction -ge 0.25) {
        [void]$parts.Add("has mixed relevance with a smaller calcification signal")
    } else {
        [void]$parts.Add("is weakly aligned to the prompt")
    }

    if ($TopPositiveKeywords) {
        [void]$parts.Add("dominant positive terms: $TopPositiveKeywords")
    }
    if ($TopCautionKeywords) {
        [void]$parts.Add("caution terms: $TopCautionKeywords")
    }

    return ($parts -join "; ")
}

function Get-Median {
    param([double[]]$Values)

    if ($Values.Count -eq 0) { return 0.0 }
    $sorted = $Values | Sort-Object
    $middle = [math]::Floor($sorted.Count / 2)
    if ($sorted.Count % 2 -eq 1) {
        return [double]$sorted[$middle]
    }
    return ([double]$sorted[$middle - 1] + [double]$sorted[$middle]) / 2.0
}

function Write-HeatmapSvg {
    param(
        [string]$Path,
        [object[]]$Rows,
        [hashtable]$CategoryShortMap
    )

    $agents = @("codex", "deer_flow", "biomni")
    $agentLabels = @{
        codex = "Codex + Skills"
        deer_flow = "DeerFlow 2"
        biomni = "Biomni"
    }
    $categories = $categoryConfigs | ForEach-Object { $_.Slug }

    $cellW = 110
    $cellH = 64
    $left = 180
    $top = 110
    $width = $left + ($cellW * $categories.Count) + 60
    $height = $top + ($cellH * $agents.Count) + 110

    function Get-CellColor([double]$j) {
        if ($j -ge 0.85) { return "#3b7ddd" }
        if ($j -ge 0.70) { return "#6fa8dc" }
        if ($j -ge 0.55) { return "#a4c2f4" }
        if ($j -ge 0.40) { return "#f6b26b" }
        return "#e06666"
    }

    $lines = New-Object System.Collections.Generic.List[string]
    [void]$lines.Add("<svg xmlns='http://www.w3.org/2000/svg' width='$width' height='$height' viewBox='0 0 $width $height'>")
    [void]$lines.Add("  <rect width='100%' height='100%' fill='white'/>")
    [void]$lines.Add("  <text x='" + ($width / 2) + "' y='36' text-anchor='middle' font-family='Arial, sans-serif' font-size='24' font-weight='bold'>Within-system run-to-run stability (Jaccard)</text>")
    [void]$lines.Add("  <text x='" + ($width / 2) + "' y='62' text-anchor='middle' font-family='Arial, sans-serif' font-size='14'>Rows are agents; columns are the six shared benchmark categories compared between run_1 and run_2.</text>")

    for ($c = 0; $c -lt $categories.Count; $c++) {
        $x = $left + ($c * $cellW) + ($cellW / 2)
        $label = $CategoryShortMap[$categories[$c]]
        [void]$lines.Add("  <text x='$x' y='95' text-anchor='middle' font-family='Arial, sans-serif' font-size='14' font-weight='bold'>$label</text>")
    }

    for ($r = 0; $r -lt $agents.Count; $r++) {
        $y = $top + ($r * $cellH)
        $agent = $agents[$r]
        $labelY = $y + 38
        [void]$lines.Add("  <text x='165' y='$labelY' text-anchor='end' font-family='Arial, sans-serif' font-size='14'>$($agentLabels[$agent])</text>")

        for ($c = 0; $c -lt $categories.Count; $c++) {
            $category = $categories[$c]
            $x = $left + ($c * $cellW)
            $row = $Rows | Where-Object { $_.agent -eq $agent -and $_.category_slug -eq $category }
            $jaccard = if ($row) { [double]$row.jaccard } else { 0.0 }
            $fill = Get-CellColor $jaccard
            $textColor = if ($jaccard -ge 0.70) { "white" } else { "black" }
            $label = "{0:N2}" -f $jaccard
            [void]$lines.Add("  <rect x='$x' y='$y' width='$cellW' height='$cellH' fill='$fill' stroke='white' stroke-width='2'/>")
            [void]$lines.Add("  <text x='" + ($x + ($cellW / 2)) + "' y='" + ($y + 38) + "' text-anchor='middle' font-family='Arial, sans-serif' font-size='18' font-weight='bold' fill='$textColor'>$label</text>")
        }
    }

    $legendY = $top + ($cellH * $agents.Count) + 30
    $legend = @(
        @{ label = ">= 0.85"; fill = "#3b7ddd" },
        @{ label = "0.70-0.84"; fill = "#6fa8dc" },
        @{ label = "0.55-0.69"; fill = "#a4c2f4" },
        @{ label = "0.40-0.54"; fill = "#f6b26b" },
        @{ label = "< 0.40"; fill = "#e06666" }
    )
    for ($i = 0; $i -lt $legend.Count; $i++) {
        $lx = $left + ($i * 110)
        [void]$lines.Add("  <rect x='$lx' y='$legendY' width='26' height='18' fill='$($legend[$i].fill)' stroke='#444' stroke-width='0.5'/>")
        [void]$lines.Add("  <text x='" + ($lx + 34) + "' y='" + ($legendY + 14) + "' font-family='Arial, sans-serif' font-size='12'>$($legend[$i].label)</text>")
    }

    [void]$lines.Add("</svg>")
    Set-Content -Path $Path -Value $lines -Encoding UTF8
}

$categoryRows = New-Object System.Collections.Generic.List[object]
$subsetRows = New-Object System.Collections.Generic.List[object]
$memberRows = New-Object System.Collections.Generic.List[object]
$systemRows = New-Object System.Collections.Generic.List[object]
$report = New-Object System.Collections.Generic.List[string]
$categoryShortMap = @{}
$categoryTitleMap = @{}
foreach ($config in $categoryConfigs) {
    $categoryShortMap[$config.Slug] = $config.Short
    $categoryTitleMap[$config.Slug] = $config.Title
}

[void]$report.Add("# Repeated-run Within-system Variance Analysis")
[void]$report.Add("")
[void]$report.Add('This report compares `run_1` and `run_2` within each agent system across the six shared calcification categories. All comparisons are based on normalized UniProt accession sets parsed directly from the exported FASTA files.')
[void]$report.Add("")

foreach ($agentConfig in $agentConfigs) {
    $jaccards = New-Object System.Collections.Generic.List[double]
    $totalRun1 = 0
    $totalRun2 = 0
    $totalShared = 0
    $totalUnion = 0
    $variableCount = 0
    $variableHighMedium = 0
    $variableLowLowMedium = 0

    [void]$report.Add("## $($agentConfig.Label)")
    [void]$report.Add("")
    [void]$report.Add("| Category | Run 1 | Run 2 | Shared | Union | Jaccard | Run1 recovery | Run2 recovery |")
    [void]$report.Add("| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |")

    foreach ($config in $categoryConfigs) {
        $run1Map = Get-FastaRecords -Path $agentConfig.Run1[$config.Slug]
        $run2Map = Get-FastaRecords -Path $agentConfig.Run2[$config.Slug]

        $run1Keys = @($run1Map.Keys)
        $run2Keys = @($run2Map.Keys)
        $sharedKeys = @($run1Keys | Where-Object { $run2Map.ContainsKey($_) } | Sort-Object -Unique)
        $unionKeys = @($run1Keys + $run2Keys | Sort-Object -Unique)
        $run1OnlyKeys = @($run1Keys | Where-Object { -not $run2Map.ContainsKey($_) } | Sort-Object -Unique)
        $run2OnlyKeys = @($run2Keys | Where-Object { -not $run1Map.ContainsKey($_) } | Sort-Object -Unique)

        $run1Count = $run1Keys.Count
        $run2Count = $run2Keys.Count
        $sharedCount = $sharedKeys.Count
        $unionCount = $unionKeys.Count
        $jaccard = if ($unionCount -gt 0) { [math]::Round($sharedCount / $unionCount, 3) } else { 0.0 }
        $run1Recovery = if ($run1Count -gt 0) { [math]::Round($sharedCount / $run1Count, 3) } else { 0.0 }
        $run2Recovery = if ($run2Count -gt 0) { [math]::Round($sharedCount / $run2Count, 3) } else { 0.0 }
        $countDelta = $run2Count - $run1Count

        [void]$jaccards.Add($jaccard)
        $totalRun1 += $run1Count
        $totalRun2 += $run2Count
        $totalShared += $sharedCount
        $totalUnion += $unionCount

        [void]$categoryRows.Add([pscustomobject]@{
            agent = $agentConfig.Key
            agent_label = $agentConfig.Label
            category_slug = $config.Slug
            category_short = $config.Short
            category_title = $config.Title
            run_1_count = $run1Count
            run_2_count = $run2Count
            shared_count = $sharedCount
            union_count = $unionCount
            jaccard = $jaccard
            run_1_recovery = $run1Recovery
            run_2_recovery = $run2Recovery
            run_1_only = $run1OnlyKeys.Count
            run_2_only = $run2OnlyKeys.Count
            count_delta = $countDelta
        })

        [void]$report.Add(("{0} | {1} | {2} | {3} | {4} | {5:N3} | {6:P1} | {7:P1} |" -f "| $($config.Short)", $run1Count, $run2Count, $sharedCount, $unionCount, $jaccard, $run1Recovery, $run2Recovery))

        $subsetKeyMap = @{
            run_1_only = $run1OnlyKeys
            shared = $sharedKeys
            run_2_only = $run2OnlyKeys
        }

        foreach ($subset in $subsetOrder) {
            $keys = @($subsetKeyMap[$subset])
            $positiveHits = New-Object System.Collections.ArrayList
            $cautionHits = New-Object System.Collections.ArrayList
            $names = New-Object System.Collections.Generic.List[string]

            foreach ($accession in $keys) {
                $proteinName = if ($subset -eq "run_1_only") {
                    $run1Map[$accession]
                } elseif ($subset -eq "run_2_only") {
                    $run2Map[$accession]
                } else {
                    if ($run2Map[$accession]) { $run2Map[$accession] } else { $run1Map[$accession] }
                }

                [void]$names.Add($proteinName)

                foreach ($hit in (Get-KeywordMatches -Text $proteinName -Keywords $config.Positive)) {
                    [void]$positiveHits.Add([string]$hit)
                }
                foreach ($hit in (Get-KeywordMatches -Text $proteinName -Keywords $config.Caution)) {
                    [void]$cautionHits.Add([string]$hit)
                }

                [void]$memberRows.Add([pscustomobject]@{
                    agent = $agentConfig.Key
                    agent_label = $agentConfig.Label
                    category_slug = $config.Slug
                    category_title = $config.Title
                    subset = $subset
                    subset_label = $subsetLabels[$subset]
                    accession = $accession
                    protein_name = $proteinName
                })
            }

            $positiveCount = if ($keys.Count -gt 0) {
                ($keys | Where-Object {
                    $proteinName = if ($subset -eq "run_1_only") { $run1Map[$_] } elseif ($subset -eq "run_2_only") { $run2Map[$_] } else { if ($run2Map[$_]) { $run2Map[$_] } else { $run1Map[$_] } }
                    (Get-KeywordMatches -Text $proteinName -Keywords $config.Positive).Count -gt 0
                }).Count
            } else { 0 }

            $cautionCount = if ($keys.Count -gt 0) {
                ($keys | Where-Object {
                    $proteinName = if ($subset -eq "run_1_only") { $run1Map[$_] } elseif ($subset -eq "run_2_only") { $run2Map[$_] } else { if ($run2Map[$_]) { $run2Map[$_] } else { $run1Map[$_] } }
                    (Get-KeywordMatches -Text $proteinName -Keywords $config.Caution).Count -gt 0
                }).Count
            } else { 0 }

            $positiveFraction = if ($keys.Count -gt 0) { [math]::Round($positiveCount / $keys.Count, 3) } else { 0.0 }
            $cautionFraction = if ($keys.Count -gt 0) { [math]::Round($cautionCount / $keys.Count, 3) } else { 0.0 }
            $relevance = Get-RelevanceLabel -PositiveFraction $positiveFraction -CautionFraction $cautionFraction

            $topProteins = if ($names.Count -gt 0) {
                ($names |
                    Group-Object |
                    Sort-Object -Property @{Expression = "Count"; Descending = $true}, @{Expression = "Name"; Descending = $false} |
                    Select-Object -First 6 |
                    ForEach-Object { "{0} ({1})" -f $_.Name, $_.Count }) -join "; "
            } else {
                ""
            }

            $topPositiveKeywords = if ($positiveHits.Count -gt 0) {
                ($positiveHits |
                    Group-Object |
                    Sort-Object -Property @{Expression = "Count"; Descending = $true}, @{Expression = "Name"; Descending = $false} |
                    Select-Object -First 4 |
                    ForEach-Object { "{0} ({1})" -f $_.Name, $_.Count }) -join ", "
            } else {
                ""
            }

            $topCautionKeywords = if ($cautionHits.Count -gt 0) {
                ($cautionHits |
                    Group-Object |
                    Sort-Object -Property @{Expression = "Count"; Descending = $true}, @{Expression = "Name"; Descending = $false} |
                    Select-Object -First 4 |
                    ForEach-Object { "{0} ({1})" -f $_.Name, $_.Count }) -join ", "
            } else {
                ""
            }

            $notes = Get-AssessmentNote -Subset $subset -Count $keys.Count -PositiveFraction $positiveFraction -CautionFraction $cautionFraction -TopPositiveKeywords $topPositiveKeywords -TopCautionKeywords $topCautionKeywords

            [void]$subsetRows.Add([pscustomobject]@{
                agent = $agentConfig.Key
                agent_label = $agentConfig.Label
                category_slug = $config.Slug
                category_short = $config.Short
                category_title = $config.Title
                subset = $subset
                subset_label = $subsetLabels[$subset]
                count = $keys.Count
                positive_fraction = $positiveFraction
                caution_fraction = $cautionFraction
                relevance = $relevance
                top_proteins = $topProteins
                notes = $notes
            })

            if ($subset -ne "shared") {
                $variableCount += $keys.Count
                if ($relevance -in @("High", "Medium")) {
                    $variableHighMedium += $keys.Count
                } else {
                    $variableLowLowMedium += $keys.Count
                }
            }
        }
    }

    $meanJaccard = [math]::Round((($jaccards | Measure-Object -Average).Average), 3)
    $medianJaccard = [math]::Round((Get-Median -Values $jaccards.ToArray()), 3)
    $minJaccard = [math]::Round((($jaccards | Measure-Object -Minimum).Minimum), 3)
    $maxJaccard = [math]::Round((($jaccards | Measure-Object -Maximum).Maximum), 3)
    $microJaccard = if ($totalUnion -gt 0) { [math]::Round($totalShared / $totalUnion, 3) } else { 0.0 }
    $variableHighMediumFraction = if ($variableCount -gt 0) { [math]::Round($variableHighMedium / $variableCount, 3) } else { 0.0 }

    $categorySummary = $categoryRows | Where-Object { $_.agent -eq $agentConfig.Key }
    $mostStable = ($categorySummary | Sort-Object -Property @{Expression = "jaccard"; Descending = $true}, @{Expression = "category_slug"; Descending = $false} | Select-Object -First 2 | ForEach-Object { $_.category_short }) -join ", "
    $mostVariable = ($categorySummary | Sort-Object -Property @{Expression = "jaccard"; Descending = $false}, @{Expression = "category_slug"; Descending = $false} | Select-Object -First 2 | ForEach-Object { $_.category_short }) -join ", "

    [void]$systemRows.Add([pscustomobject]@{
        agent = $agentConfig.Key
        agent_label = $agentConfig.Label
        mean_jaccard = $meanJaccard
        median_jaccard = $medianJaccard
        micro_jaccard = $microJaccard
        min_jaccard = $minJaccard
        max_jaccard = $maxJaccard
        total_run_1 = $totalRun1
        total_run_2 = $totalRun2
        total_shared = $totalShared
        total_union = $totalUnion
        variable_total = $variableCount
        variable_high_medium = $variableHighMedium
        variable_low_low_medium = $variableLowLowMedium
        variable_high_medium_fraction = $variableHighMediumFraction
        most_stable = $mostStable
        most_variable = $mostVariable
    })

    [void]$report.Add("")
    [void]$report.Add(("- Mean category Jaccard: {0:N3}" -f $meanJaccard))
    [void]$report.Add(("- Micro Jaccard across all category-accession pairs: {0:N3}" -f $microJaccard))
    [void]$report.Add("- Most stable categories: $mostStable")
    [void]$report.Add("- Most variable categories: $mostVariable")
    [void]$report.Add(("- Run-specific proteins in High or Medium relevance subsets: {0:P1} ({1}/{2})" -f $variableHighMediumFraction, $variableHighMedium, $variableCount))
    [void]$report.Add("")
}

$systemRows | Export-Csv (Join-Path $outDir "system_summary.tsv") -Delimiter "`t" -NoTypeInformation
$categoryRows | Export-Csv (Join-Path $outDir "category_stability.tsv") -Delimiter "`t" -NoTypeInformation
$subsetRows | Export-Csv (Join-Path $outDir "subset_relevance.tsv") -Delimiter "`t" -NoTypeInformation
$memberRows | Export-Csv (Join-Path $outDir "subset_members.tsv") -Delimiter "`t" -NoTypeInformation

Write-HeatmapSvg -Path (Join-Path $outDir "stability_heatmap.svg") -Rows $categoryRows -CategoryShortMap $categoryShortMap

[void]$report.Add("## Key takeaways")
[void]$report.Add("")
$systemRowsSorted = $systemRows | Sort-Object -Property @{Expression = "mean_jaccard"; Descending = $true}
$bestStability = $systemRowsSorted[0]
$worstStability = $systemRowsSorted[-1]
[void]$report.Add(("- Highest repeated-run stability by mean category Jaccard: {0} ({1:N3})" -f $bestStability.agent_label, $bestStability.mean_jaccard))
[void]$report.Add(("- Lowest repeated-run stability by mean category Jaccard: {0} ({1:N3})" -f $worstStability.agent_label, $worstStability.mean_jaccard))
[void]$report.Add("- See `system_summary.tsv` for aggregate metrics and `category_stability.tsv` for category-level Jaccard values.")

Set-Content -Path (Join-Path $outDir "report.md") -Value $report -Encoding UTF8
