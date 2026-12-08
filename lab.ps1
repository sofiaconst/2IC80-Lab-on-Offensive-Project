param(
    [string]$Action = "help"
)

$ErrorActionPreference = "Stop"
Set-Location $PSScriptRoot
$ComposeFile = Join-Path $PSScriptRoot `
    "infrastructure/docker-compose.yml"

function Build-Lab {
    Write-Host "Building lab environment..." -ForegroundColor Cyan

    docker compose -f $ComposeFile up -d --build --force-recreate

    if ($LASTEXITCODE -ne 0) {
        throw "Docker startup failed."
    }
}


function Open-DeviceTerminal {
    param(
        [string]$Container,
        [string]$Name,
        [string]$Color,
        [string]$Program = "bash"
    )

    $command = @"
`$Host.UI.RawUI.WindowTitle = 'LOCS | $Name'

Clear-Host
Write-Host '================================' -ForegroundColor $Color
Write-Host '  DEVICE: $Name' -ForegroundColor $Color
Write-Host '================================' -ForegroundColor $Color

docker exec -it $Container $Program
"@

    Start-Process powershell.exe -ArgumentList @(
        "-NoExit",
        "-Command",
        $command
    )
}


function Start-Client {
    Open-DeviceTerminal `
        -Container "victim" `
        -Name "VICTIM" `
        -Color "Cyan" `
        -Program "bash --rcfile /app/simulation/client.sh -i"
}

function Start-Server {
    Open-DeviceTerminal `
        -Container "gateway" `
        -Name "GATEWAY" `
        -Color "Green" `
        -Program "bash --rcfile /app/simulation/server.sh -i"
}


function Show-Help {
    Write-Host @"

LOCS Lab Orchestrator

Available commands:

  build       Build and recreate environment
  terminals   Open interactive device shells
  server      Start HTTP server
  client      Start HTTP client
  scenario    Start HTTP conversation
  status      Show container status
  down        Shut down environment
  help        Display this menu

"@
}


switch ($Action) {

    "build" {
        Build-Lab
    }

    "terminals" {
        Open-DeviceTerminal "gateway" "GATEWAY" "Green"
        Open-DeviceTerminal "victim" "VICTIM" "Cyan"
        Open-DeviceTerminal "attacker" "ATTACKER" "Red"
    }

    "server" {
        Start-Server
    }

    "client" {
        Start-Client
    }

    "scenario" {
        Start-Server
        Start-Sleep -Seconds 2
        Start-Client
    }

    "status" {
        docker compose -f $ComposeFile ps
    }

    "down" {
        docker compose -f $ComposeFile down
    }

    "help" {
        Show-Help
    }

    default {
        Write-Host "Unknown command: $Action" -ForegroundColor Red
        Show-Help
    }
}