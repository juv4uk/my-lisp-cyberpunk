$ErrorActionPreference = 'Stop'

$repoRoot = Split-Path -Parent (Split-Path -Parent $PSScriptRoot)
$installer = Join-Path $repoRoot 'tools/Install-LocalGame.ps1'

# The installer resolves GameDir before evaluating -WhatIf, so the test must
# supply a real, disposable directory rather than an assumed local game path.
$testGameRoot = Join-Path $env:TEMP "my-lisp-cyberpunk-install-test-$PID"
try {
    New-Item -ItemType Directory -Force -Path $testGameRoot | Out-Null

    $plan = & $installer -GameDir $testGameRoot -WhatIf
    $actual = @($plan | Where-Object { $_.PSObject.Properties.Name -contains 'Name' } | ForEach-Object Name)

    foreach ($expected in @(
        'adapter DLL',
        'host runtime DLL',
        'Lisp scenarios',
        'NeuralDeck Redscript'
    )) {
        if ($actual -notcontains $expected) {
            throw "Dry-run deployment did not include $expected"
        }
    }

    Write-Host 'PASS: complete NeuralDeck payload is planned for deployment.'

    # Exercise the real copy path only inside this disposable directory.
    & $installer -GameDir $testGameRoot

    $pluginRoot = Join-Path $testGameRoot 'red4ext\plugins\wsm-my-lisp-cyberpunk-plugin'
    $expectedFiles = @(
        (Join-Path $pluginRoot 'my-lisp-cyberpunk-plugin.dll'),
        (Join-Path $pluginRoot 'wsm_my_lisp_cyberpunk_dll.dll'),
        (Join-Path $pluginRoot 'scripts\dispatcher.lisp'),
        (Join-Path $testGameRoot 'r6\scripts\NeuralDeck\NeuralDeckOverlay.reds')
    )

    foreach ($expected in $expectedFiles) {
        if (-not (Test-Path -LiteralPath $expected -PathType Leaf)) {
            throw "Deployment did not copy $expected"
        }
    }

    Write-Host 'PASS: complete NeuralDeck payload is installed in the disposable directory.'
} finally {
    Remove-Item -LiteralPath $testGameRoot -Recurse -Force -ErrorAction SilentlyContinue
}
