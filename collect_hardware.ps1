$ErrorActionPreference = "SilentlyContinue"
$report = [ordered]@{}
$computer = Get-CimInstance Win32_ComputerSystem
$cpu = Get-CimInstance Win32_Processor | Select-Object -First 1 Name,NumberOfCores,NumberOfLogicalProcessors,MaxClockSpeed
$gpu = Get-CimInstance Win32_VideoController | Select-Object Name,AdapterRAM,DriverVersion
$os = Get-CimInstance Win32_OperatingSystem
$volume = Get-Volume -DriveLetter C
$report.OS = $os.Caption
$report.OSVersion = $os.Version
$report.RAM_GB = [math]::Round($computer.TotalPhysicalMemory / 1GB, 1)
$report.CPU = $cpu
$report.GPU = $gpu
$report.C_Drive_Free_GB = [math]::Round($volume.SizeRemaining / 1GB, 1)
$report.C_Drive_Total_GB = [math]::Round($volume.Size / 1GB, 1)
$report.Hostname = $env:COMPUTERNAME
$path = Join-Path (Get-Location) "jarvis-hardware-report.json"
$report | ConvertTo-Json -Depth 5 | Set-Content -Encoding UTF8 $path
$report | ConvertTo-Json -Depth 5
Write-Host "Saved report to: $path"
Write-Host "This script only reads system information and writes one local JSON file."
