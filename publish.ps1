Set-Location $PSScriptRoot

if (-not (Test-Path README.md)) {
    Set-Content -Path README.md -Value "# product-opportunity-scorer" -Encoding utf8NoBOM
}

git init

git add .
git commit -m "first commit"
git branch -M main

$remote = git remote get-url origin 2>$null
if ($LASTEXITCODE -ne 0) {
    git remote add origin https://github.com/amichaca5269/product-opportunity-scorer.git
} else {
    git remote set-url origin https://github.com/amichaca5269/product-opportunity-scorer.git
}

git push -u origin main
