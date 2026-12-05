# Copyright (c) Akerasoft 2026
param([string]$Revision = 'main')
$ErrorActionPreference = 'Stop'
$root = $PSScriptRoot
$repo = 'pdaehne/SNES-Userport-Adapter'
$commit = (Invoke-RestMethod "https://api.github.com/repos/$repo/commits/$Revision").sha
if ($commit -notmatch '^[0-9a-f]{40}$') { throw 'Could not resolve upstream revision' }
$base = "https://raw.githubusercontent.com/$repo/$commit"
$tmp = Join-Path ([IO.Path]::GetTempPath()) ([guid]::NewGuid().ToString())
New-Item -ItemType Directory $tmp | Out-Null
try {
  $sym = Join-Path $tmp 'Nintendo.kicad_sym'
  $mod = Join-Path $tmp 'SNES_Controller_Socket.kicad_mod'
  Invoke-WebRequest -UseBasicParsing "$base/Nintendo.kicad_sym" -OutFile $sym
  Invoke-WebRequest -UseBasicParsing "$base/Nintendo.pretty/SNES_Controller_Socket.kicad_mod" -OutFile $mod
  $s = Get-Content $sym -Raw
  $m = Get-Content $mod -Raw
  if ($s -notmatch '^\s*\(kicad_symbol_lib\b' -or $m -notmatch '^\s*\(footprint\s+"?SNES_Controller_Socket') { throw 'Unexpected library format' }
  $pads = @([regex]::Matches($m,'\(pad\s+"?(\d+)"?\s') | ForEach-Object { $_.Groups[1].Value } | Sort-Object -Unique)
  if (($pads -join ',') -ne '1,2,3,4,5,6,7') { throw 'Unexpected footprint pad numbers' }
  $pins = @([regex]::Matches($s,'\(number\s+"(\d+)"') | ForEach-Object { $_.Groups[1].Value } | Sort-Object -Unique)
  foreach ($p in $pads) { if ($p -notin $pins) { throw "Symbol library missing pin $p" } }
  $sd = Join-Path $root 'symbols'; $fd = Join-Path $root 'footprints/Nintendo.pretty'
  New-Item -ItemType Directory -Force $sd,$fd | Out-Null
  Copy-Item $sym $sd -Force; Copy-Item $mod $fd -Force
  $table = Join-Path $root 'sym-lib-table'
  $t = Get-Content $table -Raw
  if ($t -notmatch '\(name\s+"Nintendo"\)') {
    $entry = ' (lib (name "Nintendo")(type "KiCad")(uri "${KIPRJMOD}/symbols/Nintendo.kicad_sym")(options "")(descr "Upstream Nintendo symbols"))'
    $t = $t.TrimEnd(); $t = $t.Substring(0,$t.Length-1) + "`n" + $entry + "`n)`n"
    [IO.File]::WriteAllText($table,$t)
  }
  $hashes = @((Get-FileHash $sym).Hash,(Get-FileHash $mod).Hash)
  @{repository=$repo;commit=$commit;symbol_sha256=$hashes[0];footprint_sha256=$hashes[1]} | ConvertTo-Json | Set-Content (Join-Path $root 'nintendo-source.json') -Encoding UTF8
  Write-Host 'Downloaded. Review exact socket symbol pins, upstream license and physical fit before integration.'
} finally { Remove-Item $tmp -Recurse -Force }
