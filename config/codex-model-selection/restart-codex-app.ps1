param(
    [int]$DelaySeconds = 45,
    [string]$LogPath = 'D:\Codex\codex-restart.log'
)

function Write-Log([string]$message) {
    $ts = (Get-Date).ToString('yyyy-MM-dd HH:mm:ss')
    Add-Content -LiteralPath $LogPath -Value "$ts $message" -Encoding UTF8
}

Write-Log "scheduled: delaying ${DelaySeconds}s before restart"
Start-Sleep -Seconds $DelaySeconds
Write-Log "stopping ChatGPT desktop processes"

try {
    Get-Process -Name 'ChatGPT' -ErrorAction SilentlyContinue |
        Stop-Process -Force -ErrorAction SilentlyContinue
}
catch { Write-Log "stop ChatGPT error: $($_.Exception.Message)" }

# Stop only codex.exe instances that belong to the OpenAI.Codex app package.
try {
    Get-CimInstance Win32_Process -Filter "Name='codex.exe'" |
        Where-Object { $_.ExecutablePath -like '*\WindowsApps\OpenAI.Codex_*' } |
        ForEach-Object { Stop-Process -Id $_.ProcessId -Force -ErrorAction SilentlyContinue }
}
catch { Write-Log "stop codex error: $($_.Exception.Message)" }

Start-Sleep -Seconds 3

# Refresh the managed app-server daemon so model catalog and plugin cache changes load.
try {
    & 'C:\Users\yanya\bin\codex.cmd' app-server daemon restart | Out-Null
    Write-Log "app-server daemon restart requested"
}
catch { Write-Log "app-server daemon restart error: $($_.Exception.Message)" }

try {
    Start-Process 'shell:AppsFolder\OpenAI.Codex_2p2nqsd0c76g0!App'
    Write-Log "relaunch requested"
}
catch { Write-Log "relaunch error: $($_.Exception.Message)" }

Start-Sleep -Seconds 12
$n = (Get-Process -Name 'ChatGPT' -ErrorAction SilentlyContinue | Measure-Object).Count
Write-Log "verification: ChatGPT processes = $n"
