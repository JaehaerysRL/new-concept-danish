param(
    [switch]$SyncDrive,
    [switch]$Force,
    [string[]]$Only
)

$ErrorActionPreference = "Stop"
[Console]::OutputEncoding = [System.Text.Encoding]::UTF8

$Root = Split-Path -Parent $MyInvocation.MyCommand.Path
$DistDir = Join-Path $Root "dist"
New-Item -ItemType Directory -Force -Path $DistDir | Out-Null

# Google Drive target folder: Dansk/NCD
$DriveFolderId = "1duB6-R7kq5gv8DBrMr99lP1CusMxbqSh"

$Jobs = @(
    @{ Dir = "syllabus";     Tex = "00_NCD_Syllabus.tex";     OutPdf = "00_新概念丹麦语_总目录与语法大纲.pdf" },
    @{ Dir = "ncd1";         Tex = "NCD1_Book.tex";           OutPdf = "NCD1_Foerste_Skridt.pdf" },
    @{ Dir = "ncd2";         Tex = "NCD2_Book.tex";           OutPdf = "NCD2_Fra_Saetning_til_Tekst.pdf" },
    @{ Dir = "modul2_tests"; Tex = "NCD2_Modultest_Book.tex"; OutPdf = "NCD2_DU3_Modul2_Modultest_1_4.pdf" },
    @{ Dir = "ncd3";          Tex = "NCD3_Book.tex";           OutPdf = "NCD3_Hverdag_og_Samfund.pdf" },
    @{ Dir = "ncd3_workbook"; Tex = "NCD3_Workbook.tex";       OutPdf = "NCD3_Modul3_Ovebog.pdf" },
    @{ Dir = "modul3_tests";  Tex = "NCD3_Modultest_Book.tex"; OutPdf = "NCD3_DU3_Modul3_Modultest_1_4.pdf" },
    @{ Dir = "ncd4";         Tex = "NCD4_Book.tex";           OutPdf = "NCD4_Holdning_og_Debat.pdf" },
    @{ Dir = "modul4_tests"; Tex = "NCD4_Modultest_Book.tex"; OutPdf = "NCD4_DU3_Modul4_Modultest_1_4.pdf" },
    @{ Dir = "ncd5";         Tex = "NCD5_Book.tex";           OutPdf = "NCD5_Tanke_og_Perspektiv.pdf" }
)

$ArtifactPattern = '(\.(aux|log|out|toc|lof|lot|fls|fdb_latexmk|xdv|bbl|blg|pdf)|\.synctex\.gz)$'

# Normalize and validate -Only filter
$OnlySet = @()
if ($Only -and $Only.Count -gt 0) {
    $ValidDirs = $Jobs | ForEach-Object { $_.Dir }
    $OnlySet = @(
        $Only | ForEach-Object { $_ -split ',' } |
            ForEach-Object { $_.Trim() } |
            Where-Object { $_ -ne '' } |
            Select-Object -Unique
    )
    $Unknown = @($OnlySet | Where-Object { $ValidDirs -notcontains $_ })
    if ($Unknown.Count -gt 0) {
        throw "Unknown book directory in -Only: $($Unknown -join ', '). Valid values: $($ValidDirs -join ', ')"
    }
}

function Get-AuxSignature {
    param([string]$Dir, [string]$BaseName)
    $parts = foreach ($ext in @(".toc", ".out", ".aux")) {
        $p = Join-Path $Dir ($BaseName + $ext)
        if (Test-Path $p) { (Get-FileHash -Path $p -Algorithm SHA256).Hash } else { "MISSING" }
    }
    return ($parts -join "|")
}

function Get-BookSourceFiles {
    param([string]$BookDir)
    $files = @()
    foreach ($rel in @("common", $BookDir)) {
        $full = Join-Path $Root $rel
        if (Test-Path $full) {
            $files += Get-ChildItem -Path $full -Recurse -File | Where-Object { $_.Name -notmatch $ArtifactPattern }
        }
    }
    return $files
}

function Get-MaxWriteTimeUtc {
    param([System.IO.FileInfo[]]$Files)
    if (-not $Files -or $Files.Count -eq 0) { return [DateTime]::MinValue }
    return ($Files | Sort-Object LastWriteTimeUtc -Descending | Select-Object -First 1).LastWriteTimeUtc
}

function Test-GitRepo {
    try {
        $out = & git -C $Root rev-parse --is-inside-work-tree 2>$null
        return ($LASTEXITCODE -eq 0 -and ($out -join '').Trim() -eq 'true')
    } catch {
        return $false
    }
}

function Test-BookNeedsBuild {
    param(
        [hashtable]$Job,
        [bool]$IsGitRepo
    )

    $DistPdf = Join-Path $DistDir $Job.OutPdf
    if (-not (Test-Path $DistPdf)) {
        return @{ NeedsBuild = $true; Reason = "output PDF missing" }
    }

    $PdfTime = (Get-Item $DistPdf).LastWriteTimeUtc
    $AllSrc = Get-BookSourceFiles -BookDir $Job.Dir
    $MaxAllSrcTime = Get-MaxWriteTimeUtc -Files $AllSrc

    if (-not $IsGitRepo) {
        if ($MaxAllSrcTime -gt $PdfTime) {
            return @{ NeedsBuild = $true; Reason = "source newer than dist PDF" }
        }
        return @{ NeedsBuild = $false; Reason = "up to date" }
    }

    # Check uncommitted changes in common/ and book dir
    $RawDirty = @(& git -C $Root -c core.quotepath=false status --porcelain -uall -- common $Job.Dir 2>$null)
    $DirtySrcPaths = @()
    foreach ($line in $RawDirty) {
        if (-not $line -or $line.Length -lt 4) { continue }
        $relPath = $line.Substring(3).Trim()
        if ($relPath -match ' -> ') {
            $relPath = ($relPath -split ' -> ')[-1].Trim()
        }
        $relPath = $relPath.Trim('"')
        if ($relPath -match $ArtifactPattern) { continue }
        $DirtySrcPaths += $relPath
    }

    $DistRel = "dist/$($Job.OutPdf)"
    $DistDirtyLines = @(& git -C $Root -c core.quotepath=false status --porcelain -- $DistRel 2>$null | Where-Object { $_ -and $_.Trim() -ne '' })
    $IsDistDirty = ($DistDirtyLines.Count -gt 0)

    # Case A: uncommitted source edits
    if ($DirtySrcPaths.Count -gt 0) {
        foreach ($rel in $DirtySrcPaths) {
            $full = Join-Path $Root $rel
            if (-not (Test-Path $full)) {
                if (-not $IsDistDirty) {
                    return @{ NeedsBuild = $true; Reason = "uncommitted source deletion ($rel)" }
                }
                $parentDir = Split-Path -Parent $full
                if ((Test-Path $parentDir) -and (Get-Item $parentDir).LastWriteTimeUtc -gt $PdfTime) {
                    return @{ NeedsBuild = $true; Reason = "uncommitted source deletion newer than dist PDF" }
                }
            } else {
                if ((Get-Item $full).LastWriteTimeUtc -gt $PdfTime) {
                    return @{ NeedsBuild = $true; Reason = "uncommitted source newer than dist PDF ($rel)" }
                }
            }
        }
        if (-not $IsDistDirty) {
            return @{ NeedsBuild = $true; Reason = "uncommitted source edits" }
        }
    }

    # Case B: committed source ahead of last committed dist PDF
    $PdfCommit = ((& git -C $Root -c core.quotepath=false log -1 --format=%H -- $DistRel 2>$null) -join '').Trim()
    if (-not $PdfCommit) {
        if ($MaxAllSrcTime -gt $PdfTime) {
            return @{ NeedsBuild = $true; Reason = "untracked dist PDF older than sources" }
        }
        return @{ NeedsBuild = $false; Reason = "up to date" }
    }

    $AheadRaw = ((& git -C $Root rev-list --count "$PdfCommit..HEAD" -- common $Job.Dir 2>$null) -join '').Trim()
    $Ahead = 0
    [void][int]::TryParse($AheadRaw, [ref]$Ahead)
    if ($Ahead -gt 0) {
        if ($IsDistDirty -and $PdfTime -ge $MaxAllSrcTime) {
            return @{ NeedsBuild = $false; Reason = "locally rebuilt" }
        }
        return @{ NeedsBuild = $true; Reason = "$Ahead commit(s) touch sources after last committed PDF" }
    }

    return @{ NeedsBuild = $false; Reason = "up to date" }
}

$IsGitRepo = Test-GitRepo
$BuiltJobs = @()

foreach ($job in $Jobs) {
    $WorkDir = Join-Path $Root $job.Dir
    $TexPath = Join-Path $WorkDir $job.Tex
    if (-not (Test-Path $TexPath)) { continue }

    $ShouldBuild = $false
    $Reason = ""

    if ($OnlySet.Count -gt 0) {
        if ($OnlySet -contains $job.Dir) {
            $ShouldBuild = $true
            $Reason = "requested via -Only"
        } else {
            Write-Host "[SKIP] $($job.Dir) -> dist\$($job.OutPdf) (not in -Only)" -ForegroundColor DarkGray
            continue
        }
    } elseif ($Force) {
        $ShouldBuild = $true
        $Reason = "-Force"
    } else {
        $check = Test-BookNeedsBuild -Job $job -IsGitRepo $IsGitRepo
        $ShouldBuild = $check.NeedsBuild
        $Reason = $check.Reason
        if (-not $ShouldBuild) {
            Write-Host "[SKIP] $($job.Dir) -> dist\$($job.OutPdf) ($Reason)" -ForegroundColor DarkGray
            continue
        }
    }

    $BaseName = [System.IO.Path]::GetFileNameWithoutExtension($job.Tex)
    $MaxPasses = 4
    Write-Host "[BUILD] $($job.Dir): $($job.Tex) ($Reason; up to $MaxPasses passes)..." -ForegroundColor Cyan
    Push-Location $WorkDir
    try {
        for ($pass = 1; $pass -le $MaxPasses; $pass++) {
            $prevSig = Get-AuxSignature -Dir $WorkDir -BaseName $BaseName
            & xelatex -interaction=nonstopmode -halt-on-error $job.Tex | Out-Null
            if ($LASTEXITCODE -ne 0) {
                $LogFile = "$BaseName.log"
                if (Test-Path $LogFile) {
                    Write-Host "=== Tail of $LogFile ===" -ForegroundColor Red
                    Get-Content $LogFile -Tail 40 | ForEach-Object { Write-Host $_ }
                }
                throw "xelatex pass $pass failed for $($job.Tex)"
            }
            $currSig = Get-AuxSignature -Dir $WorkDir -BaseName $BaseName
            if ($pass -ge 2 -and $currSig -eq $prevSig) {
                Write-Host "    Converged after $pass passes." -ForegroundColor DarkGray
                break
            }
        }

        $BuiltPdf = [System.IO.Path]::ChangeExtension($job.Tex, ".pdf")
        Copy-Item -Path (Join-Path $WorkDir $BuiltPdf) -Destination (Join-Path $DistDir $job.OutPdf) -Force
        Write-Host "    Built dist\$($job.OutPdf)" -ForegroundColor Green
        $BuiltJobs += $job
    }
    finally {
        Pop-Location
    }
}

if ($BuiltJobs.Count -eq 0) {
    Write-Host "All selected books are up to date (0 rebuilt)." -ForegroundColor Green
} else {
    Write-Host "Rebuilt $($BuiltJobs.Count) book(s): $(($BuiltJobs | ForEach-Object { $_.Dir }) -join ', ')" -ForegroundColor Green
}

if ($SyncDrive) {
    Write-Host "==> Checking Google Drive (Dansk/NCD) for modified or missing PDFs..." -ForegroundColor Cyan
    $ExistingJson = & gdrive readonly ls $DriveFolderId --json | ConvertFrom-Json
    $BuiltDirs = @($BuiltJobs | ForEach-Object { $_.Dir })
    $UploadedCount = 0

    foreach ($job in $Jobs) {
        $LocalPdf = Join-Path $DistDir $job.OutPdf
        if (-not (Test-Path $LocalPdf)) { continue }

        $Match = $ExistingJson | Where-Object { $_.name -eq $job.OutPdf } | Select-Object -First 1
        $ShouldSync = $Force -or ($BuiltDirs -contains $job.Dir) -or (-not $Match)
        if (-not $ShouldSync) {
            Write-Host "    [SKIP Drive] $($job.OutPdf) (unchanged)" -ForegroundColor DarkGray
            continue
        }

        if ($Match) {
            Write-Host "    Updating existing file: $($job.OutPdf) (ID: $($Match.id))"
            & gdrive mutate update $Match.id $LocalPdf
        } else {
            Write-Host "    Uploading new file: $($job.OutPdf)"
            & gdrive mutate upload $LocalPdf --parent $DriveFolderId
        }
        $UploadedCount++
    }

    if ($UploadedCount -eq 0) {
        Write-Host "No modified or missing PDFs to sync to Google Drive." -ForegroundColor Green
    }
}

Write-Host "Done!" -ForegroundColor Green
