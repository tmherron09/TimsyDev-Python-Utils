# Timsy Utils - Development Task Runner
# Usage: .\tasks.ps1 <command>
# Example: .\tasks.ps1 test

param(
    [Parameter(Position=0)]
    [string]$Command = "help",
    [Parameter(ValueFromRemainingArguments = $true)]
    [string[]]$Options = @()
)

function Show-Help {
    Write-Host "`nTimsy Utils - Development Tasks`n" -ForegroundColor Cyan
    Write-Host "Usage: .\tasks.ps1 <command> [options]`n" -ForegroundColor Yellow
    Write-Host "Available commands:" -ForegroundColor Green
    Write-Host "  install      - Install/sync all dependencies"
    Write-Host "  test         - Run all tests"
    Write-Host "  test-cov     - Run tests with coverage report"
    Write-Host "  lint         - Check code with ruff (options: --fix, --unsafe-fixes)"
    Write-Host "  format       - Format code with ruff"
    Write-Host "  fix          - Auto-fix linting issues (same as: lint --fix)"
    Write-Host "  build        - Build the package"
    Write-Host "  clean        - Remove build artifacts"
    Write-Host "  update       - Update all dependencies"
    Write-Host "  help         - Show this help message"
    Write-Host ""
    Write-Host "Examples:" -ForegroundColor Green
    Write-Host "  .\tasks.ps1 lint"
    Write-Host "  .\tasks.ps1 lint --fix"
    Write-Host "  .\tasks.ps1 lint --fix --unsafe-fixes"
    Write-Host ""
}

function Invoke-Install {
    Write-Host "Installing dependencies..." -ForegroundColor Cyan
    uv sync
}

function Invoke-Test {
    Write-Host "Running tests..." -ForegroundColor Cyan
    uv run pytest
}

function Invoke-TestCov {
    Write-Host "Running tests with coverage..." -ForegroundColor Cyan
    uv run pytest --cov=src/timsy_utils --cov-report=html --cov-report=term
    Write-Host "`nCoverage report generated in htmlcov/index.html" -ForegroundColor Green
}

function Invoke-Lint {
    param(
        [string[]]$LintArgs = @()
    )

    $useFix = $false
    $useUnsafeFixes = $false
    $extraArgs = @()

    foreach ($arg in $LintArgs) {
        switch ($arg) {
            "--fix" { $useFix = $true }
            "--unsafe-fixes" {
                $useFix = $true
                $useUnsafeFixes = $true
            }
            default { $extraArgs += $arg }
        }
    }

    $ruffArgs = @("check")
    if ($useFix) { $ruffArgs += "--fix" }
    if ($useUnsafeFixes) { $ruffArgs += "--unsafe-fixes" }
    if ($extraArgs.Count -gt 0) { $ruffArgs += $extraArgs }
    $ruffArgs += "."

    if ($useUnsafeFixes) {
        Write-Host "Checking code with ruff and applying safe + unsafe fixes..." -ForegroundColor Cyan
    }
    elseif ($useFix) {
        Write-Host "Checking code with ruff and applying safe fixes..." -ForegroundColor Cyan
    }
    else {
        Write-Host "Checking code with ruff..." -ForegroundColor Cyan
    }

    uv run ruff @ruffArgs
}

function Invoke-Format {
    Write-Host "Formatting code with ruff..." -ForegroundColor Cyan
    uv run ruff format .
}

function Invoke-Fix {
    Write-Host "Auto-fixing linting issues..." -ForegroundColor Cyan
    Invoke-Lint -LintArgs @("--fix")
}

function Invoke-Build {
    Write-Host "Building package..." -ForegroundColor Cyan
    uv build
    Write-Host "`nBuild artifacts created in dist/" -ForegroundColor Green
}

function Invoke-Clean {
    Write-Host "Cleaning build artifacts..." -ForegroundColor Cyan

    $itemsToRemove = @(
        "dist",
        "build",
        "*.egg-info",
        "htmlcov",
        ".coverage",
        ".pytest_cache",
        "__pycache__"
    )

    foreach ($item in $itemsToRemove) {
        if (Test-Path $item) {
            Remove-Item -Recurse -Force $item
            Write-Host "  Removed: $item" -ForegroundColor Yellow
        }
    }

    # Remove __pycache__ directories recursively
    Get-ChildItem -Recurse -Directory -Filter "__pycache__" | Remove-Item -Recurse -Force
    Write-Host "Clean complete!" -ForegroundColor Green
}

function Invoke-Update {
    Write-Host "Updating dependencies..." -ForegroundColor Cyan
    uv lock --upgrade
    uv sync
    Write-Host "Dependencies updated!" -ForegroundColor Green
}

# Main command dispatcher
switch ($Command.ToLower()) {
    "install" { Invoke-Install }
    "test" { Invoke-Test }
    "test-cov" { Invoke-TestCov }
    "lint" { Invoke-Lint -LintArgs $Options }
    "format" { Invoke-Format }
    "fix" { Invoke-Fix }
    "build" { Invoke-Build }
    "clean" { Invoke-Clean }
    "update" { Invoke-Update }
    "help" { Show-Help }
    default {
        Write-Host "Unknown command: $Command`n" -ForegroundColor Red
        Show-Help
        exit 1
    }
}
