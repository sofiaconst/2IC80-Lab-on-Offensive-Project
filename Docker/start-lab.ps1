$ErrorActionPreference = "Stop"

# Run from the script's directry
Set-Location $PSScriptRoot

#Rebuild and recreate the containers
Write-Host "Rebuilding Docker environment..." -ForegroundColor Cyan

docker compose up -d --build --force-recreate

if ($LASTEXITCODE -ne 0) {
    throw "Docker startup failed."
}

#Open an interactive terminal for each device containing a container
$devices = @(
    @{
        Container = "arp-gateway"
        Name = "GATEWAY"
        IP = "10.10.10.4"
        Role = "HTTP Server"    
        Color = "Green"
    },
    @{
        Container = "arp-victim"
        Name = "VICTIM"
        IP = "10.10.10.3"
        Role = "HTTP Client"
        Color = "Cyan"
    },
    @{
        Container = "arp-attacker"
        Name = "ATTACKER"
        IP = "10.10.10.2"
        Role = "ARP Poisoning"
        Color = "Red"
    }
    @{
        Container = "dns-resolver"
        Name = "DNS_RESOLVER"
        IP = "10.10.10.5"
        Role = "Recursive DNS Server"
        Color = "Yellow"
    }
)

foreach ($device in $devices) {
    Write-Host "Opening $container terminal..."

     $command = @"
`$Host.UI.RawUI.WindowTitle = 'LOCS | $($device.Name) | $($device.IP)'

Clear-Host

Write-Host '========================================' -ForegroundColor $($device.Color)
Write-Host '  DEVICE: $($device.Name)' -ForegroundColor $($device.Color)
Write-Host '  IP:     $($device.IP)' -ForegroundColor $($device.Color)
Write-Host '  ROLE:   $($device.Role)' -ForegroundColor $($device.Color)
Write-Host '========================================' -ForegroundColor $($device.Color)
Write-Host ''

docker exec -it $($device.Container) bash
"@
 
    Start-Process powershell.exe -ArgumentList @(
        "-NoExit",
        "-Command",
        $command
    )
}

Write-Host "Lab environment ready." -ForegroundColor Green

