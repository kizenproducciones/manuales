<#
.SYNOPSIS
  Diagnóstico básico de red en Windows con PowerShell.
.DESCRIPTION
  Uso autorizado solamente. Genera un resumen en consola y opcionalmente en archivo.
.EXAMPLE
  .\02_diagnostico_red_powershell.ps1 -Gateway 192.168.0.1 -Targets 192.168.0.10,192.168.0.11
#>
[CmdletBinding()]
param(
  [string]$Gateway = "192.168.0.1",
  [string[]]$Targets = @(),
  [int[]]$Ports = @(80,443,445,3389),
  [string]$DnsName = "google.com",
  [string]$OutFile = ""
)

$ErrorActionPreference = "Continue"

function Write-Section($title) {
  $line = "=" * 70
  Write-Output "`n$line"
  Write-Output $title
  Write-Output $line
}

$report = @()
$report += "Reporte de red - $(Get-Date -Format 'yyyy-MM-dd HH:mm:ss')"
$report += "Equipo: $env:COMPUTERNAME  Usuario: $env:USERNAME"

Write-Section "1) Configuración IP"
$ipcfg = Get-NetIPConfiguration | Format-List | Out-String
Write-Output $ipcfg; $report += $ipcfg

Write-Section "2) Adaptadores"
$adapters = Get-NetAdapter | Select-Object Name,Status,LinkSpeed,MacAddress | Format-Table -AutoSize | Out-String
Write-Output $adapters; $report += $adapters

Write-Section "3) Ruta por defecto / Gateway"
$route = Get-NetRoute -AddressFamily IPv4 | Where-Object {$_.DestinationPrefix -eq "0.0.0.0/0"} | Format-Table -AutoSize | Out-String
Write-Output $route; $report += $route

Write-Section "4) Pruebas de conectividad"
$tests = @($Gateway, "8.8.8.8") + $Targets | Where-Object { $_ -and $_.Trim() } | Select-Object -Unique
foreach ($t in $tests) {
  $r = Test-Connection -ComputerName $t -Count 2 -Quiet -ErrorAction SilentlyContinue
  $status = if ($r) { "OK" } else { "FALLA" }
  $line = "{0,-20} {1}" -f $t, $status
  Write-Output $line; $report += $line
}

Write-Section "5) Resolución DNS"
try {
  $dns = Resolve-DnsName $DnsName -ErrorAction Stop | Select-Object Name,Type,IPAddress | Format-Table -AutoSize | Out-String
  Write-Output $dns; $report += $dns
} catch {
  $msg = "DNS ERROR: $($_.Exception.Message)"
  Write-Output $msg; $report += $msg
}

Write-Section "6) Puertos TCP (Test-NetConnection)"
foreach ($t in $tests) {
  foreach ($p in $Ports) {
    try {
      $tnc = Test-NetConnection -ComputerName $t -Port $p -WarningAction SilentlyContinue
      $ok = if ($tnc.TcpTestSucceeded) { "OPEN/OK" } else { "CLOSED/FILTERED" }
      $line = "{0,-20} port {1,-5} {2}" -f $t, $p, $ok
      Write-Output $line; $report += $line
    } catch {
      $line = "{0,-20} port {1,-5} ERROR" -f $t, $p
      Write-Output $line; $report += $line
    }
  }
}

Write-Section "7) Puertos en escucha"
$listening = Get-NetTCPConnection -State Listen | Select-Object -First 30 LocalAddress,LocalPort,OwningProcess | Sort-Object LocalPort | Format-Table -AutoSize | Out-String
Write-Output $listening; $report += $listening

if ($OutFile) {
  $report | Out-File -FilePath $OutFile -Encoding utf8
  Write-Output "`nReporte guardado en: $OutFile"
}