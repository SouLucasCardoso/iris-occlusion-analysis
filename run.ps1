param(
    [Parameter(Mandatory=$true, Position=0)][string]$Script,
    [Parameter(ValueFromRemainingArguments=$true)][string[]]$Argumentos
)
$ErrorActionPreference = 'Stop'
$projectPython = Join-Path $PSScriptRoot '.venv/Scripts/python.exe'
if (!(Test-Path -LiteralPath $projectPython -PathType Leaf)) {
    $projectPython = (Get-Command python -ErrorAction Stop).Source
}
$env:PYTHONUTF8 = '1'
Push-Location $PSScriptRoot
try {
    & $projectPython (Join-Path $PSScriptRoot 'scripts/run.py') $Script @Argumentos
    $projectExitCode = $LASTEXITCODE
} finally {
    Pop-Location
}
exit $projectExitCode
