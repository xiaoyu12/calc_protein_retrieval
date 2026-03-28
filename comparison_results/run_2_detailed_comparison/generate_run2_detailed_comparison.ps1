$ErrorActionPreference = "Stop"

$base = "C:\Users\zhang\OneDrive - California State University San Marcos\workspace\OrthoFinder\calc_protein_retrieval"
$outDir = Join-Path $base "comparison_results\run_2_detailed_comparison"
New-Item -ItemType Directory -Force -Path $outDir | Out-Null

$categoryConfigs = @(
    @{
        Slug = "01_inorganic_carbon_acquisition_and_carbonate_chemistry"
        Title = "Inorganic-carbon acquisition and carbonate chemistry"
        Biomni = "1 - Inorganic Carbon Acquisition"
        Positive = @("bicarbonate", "carbonic anhydrase", "hco3", "anion exchanger", "solute carrier family 4", "solute carrier family 26")
        Caution = @("formate", "nitrite", "sulfate transporter", "aquaporin", "major intrinsic protein")
    },
    @{
        Slug = "02_calcium_delivery_and_proton_pH_homeostasis"
        Title = "Calcium delivery and proton or pH homeostasis"
        Biomni = "2 - Calcium Delivery & pH Homeostasis"
        Positive = @("calcium", "cation/h+", "cation exchanger", "sodium/calcium", "calcium-transporting atpase", "cation-transporting p-type atpase", "p-type atpase", "v-type proton atpase", "vacuolar h+", "hydrogen channel", "proton channel", "vma22")
        Caution = @("ef-hand", "calmodulin-lysine", "calmodulin", "calreticulin", "calnexin", "atp synthase", "f-atpase", "plasma membrane atpase", "ion transport domain")
    },
    @{
        Slug = "03_organic_matrix_crystal_templating_and_adhesion"
        Title = "Organic matrix, crystal templating, and adhesion proteins"
        Biomni = "3 - Organic Matrix & Crystal Templating"
        Positive = @("pentapeptide", "lectin", "fibronectin", "mam", "sel1", "calcium binding", "gpa", "matrix", "acidic", "adhesion", "polysacharide-associated")
        Caution = @("egf-like", "tetratricopeptide", "tpr", "von willebrand")
    },
    @{
        Slug = "04_matrix_polysaccharide_biosynthesis_and_remodeling"
        Title = "Matrix-polysaccharide biosynthesis and remodeling"
        Biomni = "4 - Polysaccharide Biosynthesis & Remodeling"
        Positive = @("glycosyltransferase", "sulfotransferase", "sulfatase", "glycoside hydrolase", "glycosyl hydrolase", "mannosidase", "xylosyltransferase", "fucosyltransferase", "galactosyltransferase", "glucuronosyltransferase", "glucosyltransferase", "polysaccharide", "carbohydrate esterase", "deacetylase")
        Caution = @("adp-ribosyltransferase", "poly [adp-ribose]", "uncharacterized", "protein-tyrosine sulfotransferase", "parp")
    },
    @{
        Slug = "05_coccolith_vesicle_biogenesis_trafficking_and_membrane_remodeling"
        Title = "Coccolith-vesicle biogenesis, trafficking, and membrane remodeling"
        Biomni = "5 - Vesicle Biogenesis & Trafficking"
        Positive = @("snare", "syntaxin", "synaptobrevin", "vesicle", "rab", "clathrin", "coatomer", "adaptin", "adaptor protein complex", "ap-1", "ap-2", "exocyst", "dynamin", "sorting nexin", "copi", "copii", "sar1", "sec23", "myosin")
        Caution = @("atp-grasp", "phosphoinositide phospholipase c", "px domain", "adf-h", "calponin-homology", "kinesin", "dynein")
    },
    @{
        Slug = "06_signaling_and_gene_control_regulators"
        Title = "Signaling and gene-control regulators"
        Biomni = "6 - Signaling & Gene Control"
        Positive = @("phospholipase c", "phosphoinositide phospholipase c", "14-3-3", "sam domain", "calcineurin", "calcium-dependent protein kinase", "calmodulin", "ef-hand", "serine/threonine", "receptor", "kinase")
        Caution = @("myb", "homeobox", "gata", "bzip", "histidine kinase", "cyclic nucleotide-binding", "guanylate cyclase", "general transcription factor", "transcription factor")
    }
)

$regionOrder = @(
    "codex_only",
    "deer_flow_only",
    "biomni_only",
    "codex_deer_flow_only",
    "codex_biomni_only",
    "deer_flow_biomni_only",
    "all_three"
)

$regionLabels = @{
    codex_only = "Codex only"
    deer_flow_only = "deer_flow only"
    biomni_only = "Biomni only"
    codex_deer_flow_only = "Codex + deer_flow only"
    codex_biomni_only = "Codex + Biomni only"
    deer_flow_biomni_only = "deer_flow + Biomni only"
    all_three = "All three"
}

function New-Record {
    param(
        [string]$Dataset,
        [string]$CategorySlug,
        [string]$Accession,
        [string]$ProteinName,
        [string]$Organism
    )

    [pscustomobject]@{
        dataset = $Dataset
        category_slug = $CategorySlug
        accession = $Accession
        protein_name = $ProteinName
        organism = $Organism
    }
}

function Get-KeywordMatches {
    param(
        [string]$Text,
        [string[]]$Keywords
    )

    if (-not $Text) {
        return @()
    }

    $keywordHits = New-Object System.Collections.ArrayList
    foreach ($keyword in $Keywords) {
        if ($Text -match [regex]::Escape($keyword)) {
            [void]$keywordHits.Add([string]$keyword)
        }
    }
    return @($keywordHits)
}

function Get-RegionName {
    param(
        [bool]$InCodex,
        [bool]$InDeer,
        [bool]$InBiomni
    )

    if ($InCodex -and $InDeer -and $InBiomni) { return "all_three" }
    if ($InCodex -and $InDeer) { return "codex_deer_flow_only" }
    if ($InCodex -and $InBiomni) { return "codex_biomni_only" }
    if ($InDeer -and $InBiomni) { return "deer_flow_biomni_only" }
    if ($InCodex) { return "codex_only" }
    if ($InDeer) { return "deer_flow_only" }
    return "biomni_only"
}

function Get-RelevanceLabel {
    param(
        [double]$PositiveFraction,
        [double]$CautionFraction,
        [string]$Region
    )

    if ($PositiveFraction -ge 0.75 -and $CautionFraction -le 0.10) { return "High" }
    if ($PositiveFraction -ge 0.45 -and $CautionFraction -le 0.25) { return "Medium" }
    if ($PositiveFraction -ge 0.25 -and $CautionFraction -le 0.40) { return "Low-Medium" }
    return "Low"
}

function Get-RegionClass {
    param([string]$Region)

    switch ($Region) {
        "all_three" { return "cross-agent core" }
        "codex_deer_flow_only" { return "paired support without Biomni" }
        "codex_biomni_only" { return "paired support without deer_flow" }
        "deer_flow_biomni_only" { return "paired expansion without Codex" }
        "codex_only" { return "Codex-unique subset" }
        "deer_flow_only" { return "deer_flow-unique subset" }
        default { return "Biomni-unique subset" }
    }
}

function Get-AssessmentNote {
    param(
        [hashtable]$Config,
        [string]$Region,
        [int]$Count,
        [double]$PositiveFraction,
        [double]$CautionFraction,
        [string]$TopPositiveKeywords,
        [string]$TopCautionKeywords
    )

    if ($Count -eq 0) {
        return "No proteins fall into this region."
    }

    $parts = New-Object System.Collections.Generic.List[string]
    [void]$parts.Add((Get-RegionClass -Region $Region))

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

    if ($Region -eq "biomni_only" -and $CautionFraction -ge 0.20) {
        [void]$parts.Add("this looks like query broadening rather than a calcification-focused expansion")
    }

    if ($Region -eq "deer_flow_only" -and $Config.Slug -eq "03_organic_matrix_crystal_templating_and_adhesion") {
        [void]$parts.Add("these deer_flow-specific hits are useful because they capture the prompt-explicit lectin or fibronectin or MAM or Sel1 families")
    }

    if ($Region -eq "codex_only" -and $Config.Slug -eq "03_organic_matrix_crystal_templating_and_adhesion") {
        [void]$parts.Add("these Codex-specific hits are useful because they capture pentapeptide-repeat matrix candidates absent from the other outputs")
    }

    if ($Region -eq "codex_only" -and $Config.Slug -eq "06_signaling_and_gene_control_regulators" -and $CautionFraction -lt 0.15) {
        [void]$parts.Add("this supports the earlier decision to prefer Codex for a tighter signaling set")
    }

    return ($parts -join "; ")
}

function Write-VennSvg {
    param(
        [string]$Path,
        [string]$Title,
        [hashtable]$Counts,
        [int]$CodexCount,
        [int]$DeerCount,
        [int]$BiomniCount
    )

    $svg = @"
<svg xmlns="http://www.w3.org/2000/svg" width="900" height="680" viewBox="0 0 900 680">
  <rect width="100%" height="100%" fill="white" />
  <text x="450" y="36" text-anchor="middle" font-family="Arial, sans-serif" font-size="22" font-weight="bold">$Title</text>
  <text x="250" y="88" text-anchor="middle" font-family="Arial, sans-serif" font-size="18">Codex ($CodexCount)</text>
  <text x="650" y="88" text-anchor="middle" font-family="Arial, sans-serif" font-size="18">deer_flow ($DeerCount)</text>
  <text x="450" y="628" text-anchor="middle" font-family="Arial, sans-serif" font-size="18">Biomni ($BiomniCount)</text>

  <circle cx="320" cy="285" r="180" fill="#5B8FF9" fill-opacity="0.35" stroke="#3A66D6" stroke-width="3" />
  <circle cx="580" cy="285" r="180" fill="#5AD8A6" fill-opacity="0.35" stroke="#2A9D6F" stroke-width="3" />
  <circle cx="450" cy="435" r="180" fill="#F6BD16" fill-opacity="0.35" stroke="#C89200" stroke-width="3" />

  <text x="228" y="285" text-anchor="middle" font-family="Arial, sans-serif" font-size="26" font-weight="bold">$($Counts["codex_only"])</text>
  <text x="672" y="285" text-anchor="middle" font-family="Arial, sans-serif" font-size="26" font-weight="bold">$($Counts["deer_flow_only"])</text>
  <text x="450" y="545" text-anchor="middle" font-family="Arial, sans-serif" font-size="26" font-weight="bold">$($Counts["biomni_only"])</text>
  <text x="450" y="235" text-anchor="middle" font-family="Arial, sans-serif" font-size="26" font-weight="bold">$($Counts["codex_deer_flow_only"])</text>
  <text x="350" y="415" text-anchor="middle" font-family="Arial, sans-serif" font-size="26" font-weight="bold">$($Counts["codex_biomni_only"])</text>
  <text x="550" y="415" text-anchor="middle" font-family="Arial, sans-serif" font-size="26" font-weight="bold">$($Counts["deer_flow_biomni_only"])</text>
  <text x="450" y="345" text-anchor="middle" font-family="Arial, sans-serif" font-size="28" font-weight="bold">$($Counts["all_three"])</text>
</svg>
"@

    Set-Content -Path $Path -Value $svg
}

$codexManifest = Import-Csv (Join-Path $base "codex_results\run_2\manifest.tsv") -Delimiter "`t"

$deerByCategory = @{}
Get-ChildItem (Join-Path $base "deer_flow_output\run_2") -Filter "0*_*.tsv" |
    Where-Object { $_.Name -notlike "combined_*" } |
    ForEach-Object {
        $rows = Import-Csv $_.FullName -Delimiter "`t"
        if ($rows.Count -gt 0) {
            $deerByCategory[$rows[0].category_slug] = $rows
        }
    }

$biomniCsv = Import-Csv (Join-Path $base "Biomni_lab_output\run_2\coccolithophore_calcification_proteins.csv")

$overlapRows = New-Object System.Collections.Generic.List[object]
$subsetRows = New-Object System.Collections.Generic.List[object]
$relevanceRows = New-Object System.Collections.Generic.List[object]
$reportLines = New-Object System.Collections.Generic.List[string]

[void]$reportLines.Add("# Run 2 Detailed Category Comparison")
[void]$reportLines.Add("")
[void]$reportLines.Add("Generated on 2026-03-28 from the three local outputs:")
[void]$reportLines.Add('- `codex_results/run_2`')
[void]$reportLines.Add('- `deer_flow_output/run_2`')
[void]$reportLines.Add('- `Biomni_lab_output/run_2`')
[void]$reportLines.Add("")
[void]$reportLines.Add("This report compares the six shared calcification categories accession-by-accession, renders one 3-way Venn diagram per category, and evaluates the calcification relevance of each overlap subset from the prompt's perspective.")
[void]$reportLines.Add("")

foreach ($config in $categoryConfigs) {
    $codexRows = $codexManifest |
        Where-Object { $_.category_slug -eq $config.Slug } |
        ForEach-Object { New-Record -Dataset "codex" -CategorySlug $config.Slug -Accession $_.accession -ProteinName $_.protein_name -Organism $_.organism }

    $deerRows = @()
    if ($deerByCategory.ContainsKey($config.Slug)) {
        $deerRows = $deerByCategory[$config.Slug] |
            ForEach-Object { New-Record -Dataset "deer_flow" -CategorySlug $config.Slug -Accession $_.Entry -ProteinName $_."Protein names" -Organism $_.Organism }
    }

    $biomniRows = $biomniCsv |
        Where-Object { $_.Category -eq $config.Biomni } |
        ForEach-Object { New-Record -Dataset "biomni" -CategorySlug $config.Slug -Accession $_.UniProt_Accession -ProteinName $_.Protein_Name -Organism $_.Organism }

    $codexMap = @{}
    foreach ($row in $codexRows) { $codexMap[$row.accession] = $row }
    $deerMap = @{}
    foreach ($row in $deerRows) { $deerMap[$row.accession] = $row }
    $biomniMap = @{}
    foreach ($row in $biomniRows) { $biomniMap[$row.accession] = $row }

    $allAccessions = @($codexMap.Keys + $deerMap.Keys + $biomniMap.Keys | Sort-Object -Unique)
    $regionMembers = @{}
    foreach ($region in $regionOrder) {
        $regionMembers[$region] = New-Object System.Collections.Generic.List[object]
    }

    foreach ($accession in $allAccessions) {
        $inCodex = $codexMap.ContainsKey($accession)
        $inDeer = $deerMap.ContainsKey($accession)
        $inBiomni = $biomniMap.ContainsKey($accession)
        $region = Get-RegionName -InCodex $inCodex -InDeer $inDeer -InBiomni $inBiomni
        $representative = if ($inCodex) { $codexMap[$accession] } elseif ($inDeer) { $deerMap[$accession] } else { $biomniMap[$accession] }
        $datasets = @()
        if ($inCodex) { $datasets += "codex" }
        if ($inDeer) { $datasets += "deer_flow" }
        if ($inBiomni) { $datasets += "biomni" }

        $member = [pscustomobject]@{
            category_slug = $config.Slug
            category_title = $config.Title
            region = $region
            accession = $accession
            datasets = ($datasets -join ";")
            protein_name = $representative.protein_name
            organism = $representative.organism
        }
        [void]$regionMembers[$region].Add($member)
        [void]$subsetRows.Add($member)
    }

    $counts = @{}
    foreach ($region in $regionOrder) {
        $counts[$region] = $regionMembers[$region].Count
        [void]$overlapRows.Add([pscustomobject]@{
            category_slug = $config.Slug
            category_title = $config.Title
            region = $region
            region_label = $regionLabels[$region]
            count = $regionMembers[$region].Count
            codex_total = $codexMap.Count
            deer_flow_total = $deerMap.Count
            biomni_total = $biomniMap.Count
        })
    }

    $svgPath = Join-Path $outDir ("venn_" + $config.Slug + ".svg")
    Write-VennSvg -Path $svgPath -Title $config.Title -Counts $counts -CodexCount $codexMap.Count -DeerCount $deerMap.Count -BiomniCount $biomniMap.Count
    $svgMarkdownPath = ($svgPath -replace "\\", "/")

    [void]$reportLines.Add("## $($config.Title)")
    [void]$reportLines.Add("")
    [void]$reportLines.Add("- Dataset sizes: Codex = $($codexMap.Count), deer_flow = $($deerMap.Count), Biomni = $($biomniMap.Count)")
    [void]$reportLines.Add("- Triple overlap: $($counts["all_three"]); Codex-only: $($counts["codex_only"]); deer_flow-only: $($counts["deer_flow_only"]); Biomni-only: $($counts["biomni_only"])")
    [void]$reportLines.Add("")
    [void]$reportLines.Add("![Venn diagram]($svgMarkdownPath)")
    [void]$reportLines.Add("")
    [void]$reportLines.Add("| Subset | Count | Top proteins | Relevance | Notes |")
    [void]$reportLines.Add("| --- | ---: | --- | --- | --- |")

    foreach ($region in $regionOrder) {
        $members = $regionMembers[$region]
        $positiveKeywordHits = New-Object System.Collections.ArrayList
        $cautionKeywordHits = New-Object System.Collections.ArrayList

        foreach ($member in $members) {
            foreach ($hit in (Get-KeywordMatches -Text $member.protein_name -Keywords $config.Positive)) {
                [void]$positiveKeywordHits.Add([string]$hit)
            }
            foreach ($hit in (Get-KeywordMatches -Text $member.protein_name -Keywords $config.Caution)) {
                [void]$cautionKeywordHits.Add([string]$hit)
            }
        }

        $positiveFraction = 0.0
        $cautionFraction = 0.0
        if ($members.Count -gt 0) {
            $positiveCount = ($members | Where-Object { (Get-KeywordMatches -Text $_.protein_name -Keywords $config.Positive).Count -gt 0 }).Count
            $cautionCount = ($members | Where-Object { (Get-KeywordMatches -Text $_.protein_name -Keywords $config.Caution).Count -gt 0 }).Count
            $positiveFraction = [math]::Round($positiveCount / $members.Count, 3)
            $cautionFraction = [math]::Round($cautionCount / $members.Count, 3)
        }

        $topProteins = if ($members.Count -gt 0) {
            ($members |
                Group-Object protein_name |
                Sort-Object -Property @{Expression = "Count"; Descending = $true}, @{Expression = "Name"; Descending = $false} |
                Select-Object -First 6 |
                ForEach-Object { "{0} ({1})" -f $_.Name, $_.Count }) -join "; "
        } else {
            ""
        }

        $topPositiveKeywords = if ($positiveKeywordHits.Count -gt 0) {
            ($positiveKeywordHits |
                Group-Object |
                Sort-Object -Property @{Expression = "Count"; Descending = $true}, @{Expression = "Name"; Descending = $false} |
                Select-Object -First 4 |
                ForEach-Object { "{0} ({1})" -f $_.Name, $_.Count }) -join ", "
        } else {
            ""
        }

        $topCautionKeywords = if ($cautionKeywordHits.Count -gt 0) {
            ($cautionKeywordHits |
                Group-Object |
                Sort-Object -Property @{Expression = "Count"; Descending = $true}, @{Expression = "Name"; Descending = $false} |
                Select-Object -First 4 |
                ForEach-Object { "{0} ({1})" -f $_.Name, $_.Count }) -join ", "
        } else {
            ""
        }

        $label = Get-RelevanceLabel -PositiveFraction $positiveFraction -CautionFraction $cautionFraction -Region $region
        $note = Get-AssessmentNote -Config $config -Region $region -Count $members.Count -PositiveFraction $positiveFraction -CautionFraction $cautionFraction -TopPositiveKeywords $topPositiveKeywords -TopCautionKeywords $topCautionKeywords

        if ($config.Slug -eq "02_calcium_delivery_and_proton_pH_homeostasis" -and $region -eq "codex_only" -and $topProteins -match "ATPase") {
            $label = "Medium"
            $note = $note + "; these are mostly ATPase-domain calcium or proton transport candidates that fit the prompt but were not recovered by the broader runs"
        }

        if ($config.Slug -eq "05_coccolith_vesicle_biogenesis_trafficking_and_membrane_remodeling" -and $region -eq "codex_biomni_only" -and $topProteins -match "Adaptor protein complex|AP-2") {
            $label = "Medium"
            $note = $note + "; these adaptor-complex proteins are relevant trafficking machinery even though deer_flow did not recover them here"
        }

        if ($config.Slug -eq "06_signaling_and_gene_control_regulators" -and $region -eq "deer_flow_only") {
            $label = "Low-Medium"
            $note = $note + "; despite matching signaling keywords, this region is dominated by very broad EF-hand and nonspecific kinase expansions rather than tightly calcification-focused regulators"
        }

        [void]$relevanceRows.Add([pscustomobject]@{
            category_slug = $config.Slug
            category_title = $config.Title
            region = $region
            region_label = $regionLabels[$region]
            count = $members.Count
            positive_fraction = $positiveFraction
            caution_fraction = $cautionFraction
            top_proteins = $topProteins
            top_positive_keywords = $topPositiveKeywords
            top_caution_keywords = $topCautionKeywords
            relevance = $label
            notes = $note
        })

        $escapedProteins = $topProteins -replace "\|", "\|"
        $escapedNote = $note -replace "\|", "\|"
        [void]$reportLines.Add("| $($regionLabels[$region]) | $($members.Count) | $escapedProteins | $label | $escapedNote |")
    }

    [void]$reportLines.Add("")
}

$overlapRows |
    Sort-Object category_slug, region |
    Export-Csv (Join-Path $outDir "overlap_summary.tsv") -Delimiter "`t" -NoTypeInformation

$subsetRows |
    Sort-Object category_slug, region, accession |
    Export-Csv (Join-Path $outDir "subset_members.tsv") -Delimiter "`t" -NoTypeInformation

$relevanceRows |
    Sort-Object category_slug, region |
    Export-Csv (Join-Path $outDir "relevance_summary.tsv") -Delimiter "`t" -NoTypeInformation

Set-Content -Path (Join-Path $outDir "report.md") -Value $reportLines

Write-Output "Wrote:"
Write-Output "  $(Join-Path $outDir "report.md")"
Write-Output "  $(Join-Path $outDir "overlap_summary.tsv")"
Write-Output "  $(Join-Path $outDir "subset_members.tsv")"
Write-Output "  $(Join-Path $outDir "relevance_summary.tsv")"
Get-ChildItem $outDir -Filter "venn_*.svg" | Sort-Object Name | Select-Object -ExpandProperty FullName
