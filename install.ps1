# SPDX-License-Identifier: MIT
# Copyright (c) 2026 the Blocky Shorts authors. Adapted from the Inkwell Boulevard 1.0.2 installer and released
# under the MIT licence by its copyright holder.
# Blocky Shorts 2.0.0 - one-step installer for Windows 10/11 (x64).
# Run from the skill folder:   powershell -ExecutionPolicy Bypass -File .\install.ps1
# It: (1) finds Python 3.12 (installs it with winget if missing), makes .venv and installs the pinned packages;
#     (2) installs ffmpeg with winget if it is not on PATH;
#     (3) downloads the official Blender 5.2.4 (portable zip) from download.blender.org, checks its SHA-256 against
#         blender.org's published checksum file AND the value pinned below, and unpacks it into tools\blender\;
#     (4) renders the template's first frame as a check and writes tools\bench.json (this PC's render speed).
# Nothing is uploaded anywhere. No API key is needed to install.
param([switch]$SkipBlender, [switch]$SkipFfmpeg, [switch]$SkipCheck)
$ErrorActionPreference = "Continue"     # native tools write progress to stderr; failures are checked by exit code
$ProgressPreference = "SilentlyContinue"
$Root = $PSScriptRoot
Set-Location $Root
$t0 = Get-Date

function Step($msg) { Write-Host "`n== $msg" -ForegroundColor Cyan }
function Refresh-Path {
    $env:Path = [Environment]::GetEnvironmentVariable("Path", "Machine") + ";" + [Environment]::GetEnvironmentVariable("Path", "User")
}

# ---------------------------------------------------------------- 1. Python venv + pinned packages
Step "Python 3.12 and the pinned packages"
$py = $null
foreach ($c in @("py -3.12", "python")) {
    try {
        $v = & cmd /c "$c --version 2>&1"
        if ($LASTEXITCODE -eq 0 -and $v -match "Python 3\.12") { $py = $c; break }
    } catch {}
}
if (-not $py) {
    Write-Host "Python 3.12 not found: installing it with winget (Python.Python.3.12)."
    winget install --id Python.Python.3.12 -e --source winget
    Refresh-Path
    $py = "py -3.12"
}
if (-not (Test-Path ".venv\Scripts\python.exe")) { & cmd /c "$py -m venv .venv" }
& .\.venv\Scripts\python.exe -m pip install --upgrade pip --quiet
& .\.venv\Scripts\python.exe -m pip install -r requirements.txt --quiet
if ($LASTEXITCODE -ne 0) { throw "pip install failed" }
Write-Host "venv ready: .venv"

# ---------------------------------------------------------------- 2. ffmpeg
if (-not $SkipFfmpeg) {
    Step "ffmpeg"
    if (Get-Command ffmpeg -ErrorAction SilentlyContinue) {
        Write-Host "ffmpeg already on PATH: $((Get-Command ffmpeg).Source)"
    } else {
        Write-Host "Installing ffmpeg with winget (Gyan.FFmpeg)."
        winget install --id Gyan.FFmpeg -e --source winget
        Refresh-Path
        if (-not (Get-Command ffmpeg -ErrorAction SilentlyContinue)) { throw "ffmpeg is installed but not on PATH yet: open a new terminal and run install.ps1 again" }
    }
}

# ---------------------------------------------------------------- 3. Blender 5.2.4 (official download + checksum)
if (-not $SkipBlender) {
    Step "Blender 5.2.4 from download.blender.org"
    $Ver = "5.2.4"
    $Zip = "blender-$Ver-windows-x64.zip"
    $Base = "https://download.blender.org/release/Blender5.2"
    $Pinned = "bbd78f8931dc940444da4ff2983374930f9f5c092ae0e330588e9760bb9d967c"   # from blender-5.2.4.sha256 on blender.org
    $Dest = Join-Path $Root "tools\blender"
    if (Test-Path (Join-Path $Dest "blender.exe")) {
        Write-Host "Blender already in tools\blender"
    } else {
        $Tmp = Join-Path $Root "tools\_download"
        New-Item -ItemType Directory -Force $Tmp | Out-Null
        $ZipPath = Join-Path $Tmp $Zip
        Write-Host "Downloading $Base/$Zip (about 400 MB)..."
        curl.exe -L --fail -sS -o $ZipPath "$Base/$Zip"
        if ($LASTEXITCODE -ne 0) { throw "download failed" }
        $Sums = (curl.exe -sSL --fail "$Base/blender-$Ver.sha256") -split "`n"
        $Published = ($Sums | Where-Object { $_ -match [regex]::Escape($Zip) } | ForEach-Object { ($_ -split "\s+")[0] }) | Select-Object -First 1
        $Actual = (Get-FileHash $ZipPath -Algorithm SHA256).Hash.ToLower()
        Write-Host "SHA-256 published: $Published"
        Write-Host "SHA-256 download : $Actual"
        if (-not $Published -or $Actual -ne $Published.ToLower() -or $Actual -ne $Pinned) {
            Remove-Item -Force $ZipPath -ErrorAction SilentlyContinue
            throw "SHA-256 mismatch: the download is not the official Blender $Ver. The bad file ($ZipPath) was deleted; nothing was unpacked. Run install.ps1 again."
        }
        Write-Host "Checksum OK. Unpacking..."
        tar -xf $ZipPath -C $Tmp
        $Unpacked = Join-Path $Tmp "blender-$Ver-windows-x64"
        New-Item -ItemType Directory -Force $Dest | Out-Null
        Get-ChildItem $Unpacked -Force | Move-Item -Destination $Dest -Force
        Remove-Item -Recurse -Force $Tmp
    }
    & (Join-Path $Dest "blender.exe") -b --factory-startup --version | Select-Object -First 1
}

# ---------------------------------------------------------------- 4. a check render + this PC's speed
if (-not $SkipCheck) {
    Step "Check: the template's plan, numeric checks and two draft frames"
    & .\.venv\Scripts\python.exe -I tools\plan_src.py template
    & .\.venv\Scripts\python.exe -I tools\render.py template draft --frames 30,70
    if ($LASTEXITCODE -ne 0) { throw "the check render failed: see the log it names" }
    & .\.venv\Scripts\python.exe -I tools\bench.py
}

Step "Done in $([int]((Get-Date) - $t0).TotalSeconds) s"
Write-Host "Next: open Claude Code in this folder and ask for a Short (see INSTALL.md, 'Start with Claude')."
