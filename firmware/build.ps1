# Copyright (c) Akerasoft 2026
# Licensed under the LUFA-style modified MIT terms; see firmware/LICENSE.txt.
param([switch]$FetchLufa, [string]$UsbVid = "0x03EB", [string]$UsbPid = "0x2043")
$ErrorActionPreference = "Stop"
function Run-Native([string]$Exe, [string[]]$Arguments) {
    & $Exe @Arguments
    if ($LASTEXITCODE -ne 0) { throw "$Exe failed with exit code $LASTEXITCODE" }
}
Push-Location $PSScriptRoot
try {
    foreach ($tool in @("avr-gcc", "avr-objcopy", "avr-size", "make")) {
        if (-not (Get-Command $tool -ErrorAction SilentlyContinue)) { throw "Missing tool on PATH: $tool" }
    }
    if ($FetchLufa -and -not (Test-Path "LUFA")) {
        Run-Native "git" @("clone", "--branch", "LUFA-170418", "--depth", "1", "https://github.com/abcminiuser/lufa.git", "LUFA")
    }
    if (-not (Test-Path "LUFA/LUFA/Build/lufa_core.mk")) { throw "LUFA missing. Extract release 170418 into firmware/LUFA or retry with -FetchLufa." }
    Run-Native "make" @("clean", "USB_VID=$UsbVid", "USB_PID=$UsbPid")
    Run-Native "make" @("all", "USB_VID=$UsbVid", "USB_PID=$UsbPid")
    foreach ($output in @("snestousb.hex", "snestousb.elf")) {
        if (-not (Test-Path $output -PathType Leaf)) { throw "Missing build output: $output" }
        if ((Get-Item $output).Length -eq 0) { throw "Empty build output: $output" }
    }
    Run-Native "avr-size" @("snestousb.elf")
    Write-Host "Build outputs created. Hardware validation still required."
} finally { Pop-Location }
