param(
    [Parameter(Mandatory=$true)][string]$RenderDirectory
)

$ErrorActionPreference = 'Stop'
$skill = Split-Path -Parent $PSScriptRoot
$assets = Join-Path $skill 'assets'
$root = (New-Item -ItemType Directory -Path $RenderDirectory -Force).FullName
$decks = Get-Content -Raw -LiteralPath (Join-Path $assets 'library-sources.json') | ConvertFrom-Json
$powerPoint = New-Object -ComObject PowerPoint.Application

foreach ($deck in $decks) {
    $destination = (New-Item -ItemType Directory -Path (Join-Path $root $deck.id) -Force).FullName
    $file = (Resolve-Path -LiteralPath (Join-Path $assets $deck.file)).ProviderPath
    $presentation = $powerPoint.Presentations.Open($file, -1, 0, 0)
    try {
        $pageSetup = $presentation.PageSetup
        $imageHeight = [int][math]::Round(384 * $pageSetup.SlideHeight / $pageSetup.SlideWidth)
        for ($slide = 1; $slide -le $presentation.Slides.Count; $slide++) {
            $preview = Join-Path $destination ('slide-{0:D3}.png' -f $slide)
            $presentation.Slides.Item($slide).Export($preview, 'PNG', 384, $imageHeight)
        }
        Write-Output "$($deck.id): $($presentation.Slides.Count) slides rendered"
    } finally {
        $presentation.Close()
    }
}
