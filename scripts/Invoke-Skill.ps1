<#
.SYNOPSIS
PowerShell runner for standalone skill repository gro-influencer-creator-sponsorship-roi.
#>
[CmdletBinding()]
param(
    [ValidateSet('Info', 'Checklist', 'Template', 'Validate', 'InstallLocal')]
    [string]$Mode = 'Info',
    [string]$Path = '',
    [string]$TargetDir = '.agents/skills/gro-influencer-creator-sponsorship-roi'
)

$ErrorActionPreference = 'Stop'
$SkillId = '341'
$SkillSlug = 'gro-influencer-creator-sponsorship-roi'
$RepoUrl = 'https://github.com/vbc-official/gro-influencer-creator-sponsorship-roi.git'

$RequiredInputs = @(
    @{ Field = 'Campaign Objective & Target CPA'; Detail = 'Target CAC, AOV/LTV, and budget allocation for creator sponsorships.' },
    @{ Field = 'Candidate Creator Profiles'; Detail = 'Handles, platform, audience demographics, rate cards, and last 10-15 post performance.' },
    @{ Field = 'Product & Offer Details'; Detail = 'Key differentiators, proof points, and unique creator discount or landing page offer.' },
    @{ Field = 'Licensing & Whitelisting Terms'; Detail = 'Required paid ad usage duration, exclusivity window, and FTC disclosure requirements.' }
)
$Checklist = @(
    'Creator vetting scorecard with median view CPM and break-even projections.',
    'Standardized creator agreement checklist (deliverables, FTC disclosure, 90-day whitelisting rights).',
    '1-page creator creative brief template.',
    'Attribution tracker combining UTM links, unique promo codes, and post-purchase survey lift.'
)

switch ($Mode) {
    'Info' {
        [PSCustomObject]@{
            Id = $SkillId
            Slug = $SkillSlug
            Title = 'Vetting Creators, Structuring Briefs, and Tracking Sponsorship ROI'
            Category = 'Growth, Paid Ads & CRO'
            RequiredInputs = $RequiredInputs.Count
            ChecklistItems = $Checklist.Count
            CloneCommand = "git clone $RepoUrl $TargetDir"
        } | Format-List
    }
    'Checklist' {
        for ($i = 0; $i -lt $Checklist.Count; $i++) {
            Write-Output ("{0}. [ ] {1}" -f ($i + 1), $Checklist[$i])
        }
    }
    'Template' {
        $outPath = if ($Path) { $Path } else { "$SkillSlug-input.json" }
        $tpl = [ordered]@{}
        foreach ($item in $RequiredInputs) { $tpl[$item.Field] = '' }
        $tpl | ConvertTo-Json -Depth 4 | Set-Content -Path $outPath -Encoding UTF8
        Write-Output "Created template at $outPath"
    }
    'Validate' {
        if (-not $Path -or -not (Test-Path $Path)) { throw "Provide an existing JSON file via -Path." }
        $payload = Get-Content -Path $Path -Raw -Encoding UTF8 | ConvertFrom-Json
        $missing = @()
        $present = @()
        foreach ($item in $RequiredInputs) {
            $f = $item.Field
            $val = $payload.$f
            if ($null -eq $val -or [string]::IsNullOrWhiteSpace([string]$val)) { $missing += $f } else { $present += $f }
        }
        [PSCustomObject]@{ Skill = $SkillSlug; Ready = ($missing.Count -eq 0); Present = $present; Missing = $missing } | ConvertTo-Json -Depth 4
        if ($missing.Count -gt 0) { exit 2 }
    }
    'InstallLocal' {
        git clone $RepoUrl $TargetDir
    }
}
