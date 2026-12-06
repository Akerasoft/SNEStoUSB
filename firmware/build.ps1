# Copyright (c) Akerasoft 2026
# Licensed under the LUFA-style modified MIT terms; see firmware/LICENSE.txt.
param([switch]$FetchLufa, [string]$UsbVid = "0x03EB", [string]$UsbPid = "0x2043", [string]$BuildLog = "")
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
    if (Test-Path "obj") { Remove-Item "obj" -Recurse -Force }
    Run-Native "make" @("clean", "USB_VID=$UsbVid", "USB_PID=$UsbPid")
    # Apply the same narrowly scoped compatibility patch to freshly fetched LUFA.
    $eventFile = Join-Path $PSScriptRoot 'LUFA/LUFA/Drivers/USB/Core/Events.h'
    $old = 'void USB_Event_Stub(void) ATTR_CONST;'
    $new = 'void USB_Event_Stub(void); /* Akerasoft 2026: void event stub, GCC compatibility. */'
    $eventText = [IO.File]::ReadAllText($eventFile)
    if ($eventText.Contains($old)) {
        [IO.File]::WriteAllText($eventFile, $eventText.Replace($old, $new), (New-Object System.Text.UTF8Encoding($false)))
    } elseif (-not $eventText.Contains($new)) { throw 'Unexpected LUFA event declaration; review compatibility patch.' }
    # v0.72: reproduce explicit conversions on a fresh LUFA checkout.
    $patchFile = Join-Path $PSScriptRoot 'LUFA/LUFA/Drivers/USB/Core/AVR8/USBInterrupt_AVR8.h'
    $patchText = [IO.File]::ReadAllText($patchFile)
    $oldLine = 'UDIEN  &= ~(1 << WAKEUPE);'
    $newLine = 'UDIEN  &= (uint8_t)~(1 << WAKEUPE);'
    if ($patchText.Contains($oldLine)) {
        [IO.File]::WriteAllText($patchFile, $patchText.Replace($oldLine, $newLine), (New-Object System.Text.UTF8Encoding($false)))
    } elseif (-not $patchText.Contains($newLine)) { throw 'Unexpected LUFA conversion patch context; review dependency.' }
    $patchFile = Join-Path $PSScriptRoot 'LUFA/LUFA/Drivers/USB/Core/AVR8/USBInterrupt_AVR8.h'
    $patchText = [IO.File]::ReadAllText($patchFile)
    $oldLine = 'UDIEN  &= ~(1 << SUSPE);'
    $newLine = 'UDIEN  &= (uint8_t)~(1 << SUSPE);'
    if ($patchText.Contains($oldLine)) {
        [IO.File]::WriteAllText($patchFile, $patchText.Replace($oldLine, $newLine), (New-Object System.Text.UTF8Encoding($false)))
    } elseif (-not $patchText.Contains($newLine)) { throw 'Unexpected LUFA conversion patch context; review dependency.' }
    $patchFile = Join-Path $PSScriptRoot 'LUFA/LUFA/Drivers/USB/Core/AVR8/USBInterrupt_AVR8.h'
    $patchText = [IO.File]::ReadAllText($patchFile)
    $oldLine = 'UDIEN  &= ~(1 << EORSTE);'
    $newLine = 'UDIEN  &= (uint8_t)~(1 << EORSTE);'
    if ($patchText.Contains($oldLine)) {
        [IO.File]::WriteAllText($patchFile, $patchText.Replace($oldLine, $newLine), (New-Object System.Text.UTF8Encoding($false)))
    } elseif (-not $patchText.Contains($newLine)) { throw 'Unexpected LUFA conversion patch context; review dependency.' }
    $patchFile = Join-Path $PSScriptRoot 'LUFA/LUFA/Drivers/USB/Core/AVR8/USBInterrupt_AVR8.h'
    $patchText = [IO.File]::ReadAllText($patchFile)
    $oldLine = 'UDIEN  &= ~(1 << SOFE);'
    $newLine = 'UDIEN  &= (uint8_t)~(1 << SOFE);'
    if ($patchText.Contains($oldLine)) {
        [IO.File]::WriteAllText($patchFile, $patchText.Replace($oldLine, $newLine), (New-Object System.Text.UTF8Encoding($false)))
    } elseif (-not $patchText.Contains($newLine)) { throw 'Unexpected LUFA conversion patch context; review dependency.' }
    $patchFile = Join-Path $PSScriptRoot 'LUFA/LUFA/Drivers/USB/Core/AVR8/USBInterrupt_AVR8.h'
    $patchText = [IO.File]::ReadAllText($patchFile)
    $oldLine = 'UEIENX &= ~(1 << RXSTPE);'
    $newLine = 'UEIENX &= (uint8_t)~(1 << RXSTPE);'
    if ($patchText.Contains($oldLine)) {
        [IO.File]::WriteAllText($patchFile, $patchText.Replace($oldLine, $newLine), (New-Object System.Text.UTF8Encoding($false)))
    } elseif (-not $patchText.Contains($newLine)) { throw 'Unexpected LUFA conversion patch context; review dependency.' }
    $patchFile = Join-Path $PSScriptRoot 'LUFA/LUFA/Drivers/USB/Core/AVR8/USBInterrupt_AVR8.h'
    $patchText = [IO.File]::ReadAllText($patchFile)
    $oldLine = 'UDINT  &= ~(1 << WAKEUPI);'
    $newLine = 'UDINT  &= (uint8_t)~(1 << WAKEUPI);'
    if ($patchText.Contains($oldLine)) {
        [IO.File]::WriteAllText($patchFile, $patchText.Replace($oldLine, $newLine), (New-Object System.Text.UTF8Encoding($false)))
    } elseif (-not $patchText.Contains($newLine)) { throw 'Unexpected LUFA conversion patch context; review dependency.' }
    $patchFile = Join-Path $PSScriptRoot 'LUFA/LUFA/Drivers/USB/Core/AVR8/USBInterrupt_AVR8.h'
    $patchText = [IO.File]::ReadAllText($patchFile)
    $oldLine = 'UDINT  &= ~(1 << SUSPI);'
    $newLine = 'UDINT  &= (uint8_t)~(1 << SUSPI);'
    if ($patchText.Contains($oldLine)) {
        [IO.File]::WriteAllText($patchFile, $patchText.Replace($oldLine, $newLine), (New-Object System.Text.UTF8Encoding($false)))
    } elseif (-not $patchText.Contains($newLine)) { throw 'Unexpected LUFA conversion patch context; review dependency.' }
    $patchFile = Join-Path $PSScriptRoot 'LUFA/LUFA/Drivers/USB/Core/AVR8/USBInterrupt_AVR8.h'
    $patchText = [IO.File]::ReadAllText($patchFile)
    $oldLine = 'UDINT  &= ~(1 << EORSTI);'
    $newLine = 'UDINT  &= (uint8_t)~(1 << EORSTI);'
    if ($patchText.Contains($oldLine)) {
        [IO.File]::WriteAllText($patchFile, $patchText.Replace($oldLine, $newLine), (New-Object System.Text.UTF8Encoding($false)))
    } elseif (-not $patchText.Contains($newLine)) { throw 'Unexpected LUFA conversion patch context; review dependency.' }
    $patchFile = Join-Path $PSScriptRoot 'LUFA/LUFA/Drivers/USB/Core/AVR8/USBInterrupt_AVR8.h'
    $patchText = [IO.File]::ReadAllText($patchFile)
    $oldLine = 'UDINT  &= ~(1 << SOFI);'
    $newLine = 'UDINT  &= (uint8_t)~(1 << SOFI);'
    if ($patchText.Contains($oldLine)) {
        [IO.File]::WriteAllText($patchFile, $patchText.Replace($oldLine, $newLine), (New-Object System.Text.UTF8Encoding($false)))
    } elseif (-not $patchText.Contains($newLine)) { throw 'Unexpected LUFA conversion patch context; review dependency.' }
    $patchFile = Join-Path $PSScriptRoot 'LUFA/LUFA/Drivers/USB/Core/AVR8/USBInterrupt_AVR8.h'
    $patchText = [IO.File]::ReadAllText($patchFile)
    $oldLine = 'UEINTX &= ~(1 << RXSTPI);'
    $newLine = 'UEINTX &= (uint8_t)~(1 << RXSTPI);'
    if ($patchText.Contains($oldLine)) {
        [IO.File]::WriteAllText($patchFile, $patchText.Replace($oldLine, $newLine), (New-Object System.Text.UTF8Encoding($false)))
    } elseif (-not $patchText.Contains($newLine)) { throw 'Unexpected LUFA conversion patch context; review dependency.' }
    $patchFile = Join-Path $PSScriptRoot 'LUFA/LUFA/Drivers/USB/Core/AVR8/Endpoint_AVR8.h'
    $patchText = [IO.File]::ReadAllText($patchFile)
    $oldLine = 'UECONX &= ~(1 << EPEN);'
    $newLine = 'UECONX &= (uint8_t)~(1 << EPEN);'
    if ($patchText.Contains($oldLine)) {
        [IO.File]::WriteAllText($patchFile, $patchText.Replace($oldLine, $newLine), (New-Object System.Text.UTF8Encoding($false)))
    } elseif (-not $patchText.Contains($newLine)) { throw 'Unexpected LUFA conversion patch context; review dependency.' }
    $patchFile = Join-Path $PSScriptRoot 'LUFA/LUFA/Drivers/USB/Core/AVR8/Endpoint_AVR8.h'
    $patchText = [IO.File]::ReadAllText($patchFile)
    $oldLine = 'UEINTX &= ~(1 << RXSTPI);'
    $newLine = 'UEINTX &= (uint8_t)~(1 << RXSTPI);'
    if ($patchText.Contains($oldLine)) {
        [IO.File]::WriteAllText($patchFile, $patchText.Replace($oldLine, $newLine), (New-Object System.Text.UTF8Encoding($false)))
    } elseif (-not $patchText.Contains($newLine)) { throw 'Unexpected LUFA conversion patch context; review dependency.' }
    $patchFile = Join-Path $PSScriptRoot 'LUFA/LUFA/Drivers/USB/Core/AVR8/Endpoint_AVR8.h'
    $patchText = [IO.File]::ReadAllText($patchFile)
    $oldLine = 'UEINTX &= ~((1 << TXINI) | (1 << FIFOCON));'
    $newLine = 'UEINTX &= (uint8_t)~((1 << TXINI) | (1 << FIFOCON));'
    if ($patchText.Contains($oldLine)) {
        [IO.File]::WriteAllText($patchFile, $patchText.Replace($oldLine, $newLine), (New-Object System.Text.UTF8Encoding($false)))
    } elseif (-not $patchText.Contains($newLine)) { throw 'Unexpected LUFA conversion patch context; review dependency.' }
    $patchFile = Join-Path $PSScriptRoot 'LUFA/LUFA/Drivers/USB/Core/AVR8/Endpoint_AVR8.h'
    $patchText = [IO.File]::ReadAllText($patchFile)
    $oldLine = 'UEINTX &= ~((1 << RXOUTI) | (1 << FIFOCON));'
    $newLine = 'UEINTX &= (uint8_t)~((1 << RXOUTI) | (1 << FIFOCON));'
    if ($patchText.Contains($oldLine)) {
        [IO.File]::WriteAllText($patchFile, $patchText.Replace($oldLine, $newLine), (New-Object System.Text.UTF8Encoding($false)))
    } elseif (-not $patchText.Contains($newLine)) { throw 'Unexpected LUFA conversion patch context; review dependency.' }
    $patchFile = Join-Path $PSScriptRoot 'LUFA/LUFA/Drivers/USB/Core/AVR8/Endpoint_AVR8.h'
    $patchText = [IO.File]::ReadAllText($patchFile)
    $oldLine = 'UECFG0X = ((UECFG0X & ~(1 << EPDIR)) | (DirectionMask ? (1 << EPDIR) : 0));'
    $newLine = 'UECFG0X = (uint8_t)((UECFG0X & ~(1 << EPDIR)) | (DirectionMask ? (1 << EPDIR) : 0));'
    if ($patchText.Contains($oldLine)) {
        [IO.File]::WriteAllText($patchFile, $patchText.Replace($oldLine, $newLine), (New-Object System.Text.UTF8Encoding($false)))
    } elseif (-not $patchText.Contains($newLine)) { throw 'Unexpected LUFA conversion patch context; review dependency.' }
    $patchFile = Join-Path $PSScriptRoot 'LUFA/LUFA/Drivers/USB/Core/AVR8/Endpoint_AVR8.h'
    $patchText = [IO.File]::ReadAllText($patchFile)
    $oldLine = 'UEDATX = (Data >> 8);'
    $newLine = 'UEDATX = (uint8_t)(Data >> 8);'
    if ($patchText.Contains($oldLine)) {
        [IO.File]::WriteAllText($patchFile, $patchText.Replace($oldLine, $newLine), (New-Object System.Text.UTF8Encoding($false)))
    } elseif (-not $patchText.Contains($newLine)) { throw 'Unexpected LUFA conversion patch context; review dependency.' }
    $patchFile = Join-Path $PSScriptRoot 'LUFA/LUFA/Drivers/USB/Core/AVR8/Endpoint_AVR8.h'
    $patchText = [IO.File]::ReadAllText($patchFile)
    $oldLine = 'UEDATX = (Data >> 16);'
    $newLine = 'UEDATX = (uint8_t)(Data >> 16);'
    if ($patchText.Contains($oldLine)) {
        [IO.File]::WriteAllText($patchFile, $patchText.Replace($oldLine, $newLine), (New-Object System.Text.UTF8Encoding($false)))
    } elseif (-not $patchText.Contains($newLine)) { throw 'Unexpected LUFA conversion patch context; review dependency.' }
    $patchFile = Join-Path $PSScriptRoot 'LUFA/LUFA/Drivers/USB/Core/AVR8/Endpoint_AVR8.h'
    $patchText = [IO.File]::ReadAllText($patchFile)
    $oldLine = 'UEDATX = (Data >> 24);'
    $newLine = 'UEDATX = (uint8_t)(Data >> 24);'
    if ($patchText.Contains($oldLine)) {
        [IO.File]::WriteAllText($patchFile, $patchText.Replace($oldLine, $newLine), (New-Object System.Text.UTF8Encoding($false)))
    } elseif (-not $patchText.Contains($newLine)) { throw 'Unexpected LUFA conversion patch context; review dependency.' }
    $patchFile = Join-Path $PSScriptRoot 'LUFA/LUFA/Drivers/USB/Core/AVR8/USBController_AVR8.h'
    $patchText = [IO.File]::ReadAllText($patchFile)
    $oldLine = 'UDCON  &= ~(1 << DETACH);'
    $newLine = 'UDCON  &= (uint8_t)~(1 << DETACH);'
    if ($patchText.Contains($oldLine)) {
        [IO.File]::WriteAllText($patchFile, $patchText.Replace($oldLine, $newLine), (New-Object System.Text.UTF8Encoding($false)))
    } elseif (-not $patchText.Contains($newLine)) { throw 'Unexpected LUFA conversion patch context; review dependency.' }
    $patchFile = Join-Path $PSScriptRoot 'LUFA/LUFA/Drivers/USB/Core/AVR8/USBController_AVR8.h'
    $patchText = [IO.File]::ReadAllText($patchFile)
    $oldLine = 'REGCR  &= ~(1 << REGDIS);'
    $newLine = 'REGCR  &= (uint8_t)~(1 << REGDIS);'
    if ($patchText.Contains($oldLine)) {
        [IO.File]::WriteAllText($patchFile, $patchText.Replace($oldLine, $newLine), (New-Object System.Text.UTF8Encoding($false)))
    } elseif (-not $patchText.Contains($newLine)) { throw 'Unexpected LUFA conversion patch context; review dependency.' }
    $patchFile = Join-Path $PSScriptRoot 'LUFA/LUFA/Drivers/USB/Core/AVR8/USBController_AVR8.h'
    $patchText = [IO.File]::ReadAllText($patchFile)
    $oldLine = 'USBCON &= ~(1 << FRZCLK);'
    $newLine = 'USBCON &= (uint8_t)~(1 << FRZCLK);'
    if ($patchText.Contains($oldLine)) {
        [IO.File]::WriteAllText($patchFile, $patchText.Replace($oldLine, $newLine), (New-Object System.Text.UTF8Encoding($false)))
    } elseif (-not $patchText.Contains($newLine)) { throw 'Unexpected LUFA conversion patch context; review dependency.' }
    $patchFile = Join-Path $PSScriptRoot 'LUFA/LUFA/Drivers/USB/Core/AVR8/USBController_AVR8.h'
    $patchText = [IO.File]::ReadAllText($patchFile)
    $oldLine = 'USBCON &= ~(1 << USBE);'
    $newLine = 'USBCON &= (uint8_t)~(1 << USBE);'
    if ($patchText.Contains($oldLine)) {
        [IO.File]::WriteAllText($patchFile, $patchText.Replace($oldLine, $newLine), (New-Object System.Text.UTF8Encoding($false)))
    } elseif (-not $patchText.Contains($newLine)) { throw 'Unexpected LUFA conversion patch context; review dependency.' }
    $patchFile = Join-Path $PSScriptRoot 'LUFA/LUFA/Drivers/USB/Class/Device/AudioClassDevice.h'
    $patchText = [IO.File]::ReadAllText($patchFile)
    $oldLine = 'Sample = Endpoint_Read_8();'
    $newLine = 'Sample = (int8_t)Endpoint_Read_8();'
    if ($patchText.Contains($oldLine)) {
        [IO.File]::WriteAllText($patchFile, $patchText.Replace($oldLine, $newLine), (New-Object System.Text.UTF8Encoding($false)))
    } elseif (-not $patchText.Contains($newLine)) { throw 'Unexpected LUFA conversion patch context; review dependency.' }
    $patchFile = Join-Path $PSScriptRoot 'LUFA/LUFA/Drivers/USB/Class/Device/AudioClassDevice.h'
    $patchText = [IO.File]::ReadAllText($patchFile)
    $oldLine = 'Endpoint_Write_8(Sample);'
    $newLine = 'Endpoint_Write_8((uint8_t)Sample);'
    if ($patchText.Contains($oldLine)) {
        [IO.File]::WriteAllText($patchFile, $patchText.Replace($oldLine, $newLine), (New-Object System.Text.UTF8Encoding($false)))
    } elseif (-not $patchText.Contains($newLine)) { throw 'Unexpected LUFA conversion patch context; review dependency.' }
    $patchFile = Join-Path $PSScriptRoot 'LUFA/LUFA/Drivers/USB/Class/Device/AudioClassDevice.h'
    $patchText = [IO.File]::ReadAllText($patchFile)
    $oldLine = 'Endpoint_Write_16_LE(Sample);'
    $newLine = 'Endpoint_Write_16_LE((uint16_t)Sample);'
    if ($patchText.Contains($oldLine)) {
        [IO.File]::WriteAllText($patchFile, $patchText.Replace($oldLine, $newLine), (New-Object System.Text.UTF8Encoding($false)))
    } elseif (-not $patchText.Contains($newLine)) { throw 'Unexpected LUFA conversion patch context; review dependency.' }
    $patchFile = Join-Path $PSScriptRoot 'LUFA/LUFA/Drivers/USB/Class/Device/AudioClassDevice.h'
    $patchText = [IO.File]::ReadAllText($patchFile)
    $oldLine = 'Endpoint_Write_8(Sample >> 16);'
    $newLine = 'Endpoint_Write_8((uint8_t)((uint32_t)Sample >> 16));'
    if ($patchText.Contains($oldLine)) {
        [IO.File]::WriteAllText($patchFile, $patchText.Replace($oldLine, $newLine), (New-Object System.Text.UTF8Encoding($false)))
    } elseif (-not $patchText.Contains($newLine)) { throw 'Unexpected LUFA conversion patch context; review dependency.' }
    if (-not $BuildLog) { $BuildLog = Join-Path $PSScriptRoot 'firmware-build.log' }
    # Windows PowerShell can wrap native stderr as ErrorRecord objects.
    $savedPreference = $ErrorActionPreference
    try {
        $ErrorActionPreference = 'Continue'
        & make all "USB_VID=$UsbVid" "USB_PID=$UsbPid" 2>&1 | ForEach-Object { $_.ToString() } | Tee-Object -FilePath $BuildLog | Write-Host
        $buildExit = $LASTEXITCODE
    } finally { $ErrorActionPreference = $savedPreference }
    if ($buildExit -ne 0) { throw "make failed with exit code $buildExit" }
    $warningCount = @(Select-String -Path $BuildLog -Pattern '(?i)\bwarning\s*:' -AllMatches | ForEach-Object { $_.Matches } ).Count
    Write-Host "Compiler/linker warning diagnostics: $warningCount"
    if ($warningCount -ne 0) { throw "Firmware warning gate failed: $warningCount warning diagnostics" }
    foreach ($output in @("snestousb.hex", "snestousb.elf")) {
        if (-not (Test-Path $output -PathType Leaf)) { throw "Missing build output: $output" }
        if ((Get-Item $output).Length -eq 0) { throw "Empty build output: $output" }
    }
    Run-Native "avr-size" @("snestousb.elf")
    Write-Host "Build outputs created. Hardware validation still required."
} finally { Pop-Location }
