param(
    [Parameter(Mandatory = $true)]
    [string]$PythonFile
)

$ErrorActionPreference = "Stop"

$repositoryRoot = git rev-parse --show-toplevel
if ($LASTEXITCODE -ne 0) {
    exit $LASTEXITCODE
}

Set-Location -LiteralPath $repositoryRoot

& python $PythonFile
$runExitCode = $LASTEXITCODE
if ($runExitCode -ne 0) {
    Write-Error "Python exited with code $runExitCode; no commit or push was performed."
    exit $runExitCode
}

git add --all
if ($LASTEXITCODE -ne 0) {
    exit $LASTEXITCODE
}

git diff --cached --quiet
$diffExitCode = $LASTEXITCODE
if ($diffExitCode -eq 0) {
    Write-Host "Python ran successfully; no workspace changes to commit."
    exit 0
}
if ($diffExitCode -ne 1) {
    exit $diffExitCode
}

git commit -m "chore: save workspace changes after Python run" -m "Co-authored-by: Copilot <223556219+Copilot@users.noreply.github.com>"
if ($LASTEXITCODE -ne 0) {
    exit $LASTEXITCODE
}

git push
exit $LASTEXITCODE
