param(
    [Parameter(Mandatory = $true)]
    [string]$SourceDir,

    [Parameter(Mandatory = $true)]
    [string]$OutputDir,

    [string]$Manifest,

    [switch]$Overwrite
)

$ErrorActionPreference = 'Stop'
Add-Type -AssemblyName System.Drawing

$sourcePath = (Resolve-Path -LiteralPath $SourceDir).Path
$outputPath = [System.IO.Path]::GetFullPath($OutputDir)

if ($outputPath -eq $sourcePath) {
    throw 'OutputDir must differ from SourceDir.'
}

[System.IO.Directory]::CreateDirectory($outputPath) | Out-Null

$rules = @{}
if ($Manifest) {
    foreach ($row in (Import-Csv -LiteralPath $Manifest -Encoding UTF8)) {
        if (-not $row.filename) {
            throw 'Every manifest row must contain filename.'
        }
        $treatment = if ($row.treatment) { $row.treatment.ToLowerInvariant() } else { 'badge' }
        if ($treatment -notin @('badge', 'circle', 'white-circle', 'remove-white-bg')) {
            throw "Unsupported treatment '$treatment' for '$($row.filename)'."
        }
        $padding = if ($row.padding -ne $null -and $row.padding -ne '') { [int]$row.padding } else { 0 }
        if ($padding -lt 0 -or $padding -gt 50) {
            throw "Padding must be between 0 and 50 for '$($row.filename)'."
        }
        $rules[$row.filename] = @{ Treatment = $treatment; Padding = $padding }
    }
}

$files = @(Get-ChildItem -LiteralPath $sourcePath -File -Filter '*.png')
if ($files.Count -eq 0) {
    throw 'No PNG files found.'
}

$jobs = @()
$seen = @{}
foreach ($file in $files) {
    $base = $file.BaseName
    if ($base -match '^\d+_(.+)_([A-Z]{3})(?:\s*\d+)?$') {
        $cleanName = $Matches[1]
        $matchedPattern = $true
    } else {
        $cleanName = $base
        $matchedPattern = $false
    }

    $outputName = "$cleanName.png"
    $key = $outputName.ToLowerInvariant()
    if ($seen.ContainsKey($key)) {
        throw "Filename collision: '$($seen[$key])' and '$($file.Name)' both resolve to '$outputName'."
    }
    $seen[$key] = $file.Name

    $rule = if ($rules.ContainsKey($file.Name)) {
        $rules[$file.Name]
    } else {
        @{ Treatment = 'badge'; Padding = 0 }
    }

    $jobs += [pscustomobject]@{
        Input = $file.FullName
        InputName = $file.Name
        Output = Join-Path $outputPath $outputName
        Treatment = $rule.Treatment
        Padding = [int]$rule.Padding
        MatchedPattern = $matchedPattern
    }
}

foreach ($job in $jobs) {
    if ((Test-Path -LiteralPath $job.Output) -and -not $Overwrite) {
        throw "Output exists: '$($job.Output)'. Use -Overwrite only when replacement is intended."
    }
}

function Remove-BorderConnectedWhite {
    param(
        [Parameter(Mandatory = $true)]
        [System.Drawing.Bitmap]$Bitmap,
        [int]$Threshold = 230
    )

    $width = $Bitmap.Width
    $height = $Bitmap.Height
    $visited = New-Object 'bool[]' ($width * $height)
    $queue = [System.Collections.Generic.Queue[System.Drawing.Point]]::new()

    for ($x = 0; $x -lt $width; $x++) {
        $queue.Enqueue([System.Drawing.Point]::new($x, 0))
        if ($height -gt 1) {
            $queue.Enqueue([System.Drawing.Point]::new($x, $height - 1))
        }
    }
    for ($y = 1; $y -lt ($height - 1); $y++) {
        $queue.Enqueue([System.Drawing.Point]::new(0, $y))
        if ($width -gt 1) {
            $queue.Enqueue([System.Drawing.Point]::new($width - 1, $y))
        }
    }

    while ($queue.Count -gt 0) {
        $point = $queue.Dequeue()
        $index = ($point.Y * $width) + $point.X
        if ($visited[$index]) {
            continue
        }
        $visited[$index] = $true

        $color = $Bitmap.GetPixel($point.X, $point.Y)
        $isTransparent = $color.A -eq 0
        $isNearWhite = (
            $color.A -gt 0 -and
            $color.R -ge $Threshold -and
            $color.G -ge $Threshold -and
            $color.B -ge $Threshold
        )
        if (-not $isTransparent -and -not $isNearWhite) {
            continue
        }

        if ($isNearWhite) {
            $Bitmap.SetPixel(
                $point.X,
                $point.Y,
                [System.Drawing.Color]::FromArgb(0, $color.R, $color.G, $color.B)
            )
        }

        if ($point.X -gt 0) {
            $queue.Enqueue([System.Drawing.Point]::new($point.X - 1, $point.Y))
        }
        if ($point.X -lt ($width - 1)) {
            $queue.Enqueue([System.Drawing.Point]::new($point.X + 1, $point.Y))
        }
        if ($point.Y -gt 0) {
            $queue.Enqueue([System.Drawing.Point]::new($point.X, $point.Y - 1))
        }
        if ($point.Y -lt ($height - 1)) {
            $queue.Enqueue([System.Drawing.Point]::new($point.X, $point.Y + 1))
        }
    }
}

function New-RoundedOutput {
    param([pscustomobject]$Job)

    $source = [System.Drawing.Image]::FromFile($Job.Input)
    try {
        $working = [System.Drawing.Bitmap]::new(
            $source.Width,
            $source.Height,
            [System.Drawing.Imaging.PixelFormat]::Format32bppArgb
        )
        $workingGraphics = [System.Drawing.Graphics]::FromImage($working)
        try {
            $workingGraphics.Clear([System.Drawing.Color]::Transparent)
            $workingGraphics.CompositingMode = [System.Drawing.Drawing2D.CompositingMode]::SourceCopy
            $workingGraphics.DrawImage($source, 0, 0, $source.Width, $source.Height)
        } finally {
            $workingGraphics.Dispose()
        }

        if ($Job.Treatment -eq 'remove-white-bg') {
            Remove-BorderConnectedWhite -Bitmap $working
        }

        try {
        $minX = $source.Width
        $minY = $source.Height
        $maxX = -1
        $maxY = -1
        for ($sy = 0; $sy -lt $source.Height; $sy++) {
            for ($sx = 0; $sx -lt $source.Width; $sx++) {
                if ($working.GetPixel($sx, $sy).A -gt 0) {
                    if ($sx -lt $minX) { $minX = $sx }
                    if ($sy -lt $minY) { $minY = $sy }
                    if ($sx -gt $maxX) { $maxX = $sx }
                    if ($sy -gt $maxY) { $maxY = $sy }
                }
            }
        }
        if ($maxX -lt $minX -or $maxY -lt $minY) {
            throw "No visible pixels found in '$($Job.InputName)'."
        }
        $sourceRect = [System.Drawing.Rectangle]::new(
            $minX,
            $minY,
            $maxX - $minX + 1,
            $maxY - $minY + 1
        )

        $bitmap = [System.Drawing.Bitmap]::new(
            250,
            250,
            [System.Drawing.Imaging.PixelFormat]::Format32bppArgb
        )
        try {
            $graphics = [System.Drawing.Graphics]::FromImage($bitmap)
            try {
                $graphics.Clear([System.Drawing.Color]::Transparent)
                $graphics.CompositingQuality = [System.Drawing.Drawing2D.CompositingQuality]::HighQuality
                $graphics.InterpolationMode = [System.Drawing.Drawing2D.InterpolationMode]::HighQualityBicubic
                $graphics.SmoothingMode = [System.Drawing.Drawing2D.SmoothingMode]::AntiAlias
                $graphics.PixelOffsetMode = [System.Drawing.Drawing2D.PixelOffsetMode]::HighQuality

                $padding = $Job.Padding
                $targetSize = 250 - (2 * $padding)
                $scale = [Math]::Min($targetSize / $sourceRect.Width, $targetSize / $sourceRect.Height)
                $width = [Math]::Max(1, [int][Math]::Round($sourceRect.Width * $scale))
                $height = [Math]::Max(1, [int][Math]::Round($sourceRect.Height * $scale))
                $x = [int][Math]::Round((250 - $width) / 2)
                $y = [int][Math]::Round((250 - $height) / 2)
                $destinationRect = [System.Drawing.Rectangle]::new($x, $y, $width, $height)

                if ($Job.Treatment -eq 'white-circle') {
                    $brush = [System.Drawing.SolidBrush]::new([System.Drawing.Color]::White)
                    try {
                        $graphics.FillEllipse($brush, 0, 0, 250, 250)
                    } finally {
                        $brush.Dispose()
                    }
                }

                if ($Job.Treatment -in @('circle', 'white-circle')) {
                    $clip = [System.Drawing.Drawing2D.GraphicsPath]::new()
                    try {
                        $clip.AddEllipse(0, 0, 250, 250)
                        $graphics.SetClip($clip)
                        $graphics.DrawImage(
                            $working,
                            $destinationRect,
                            $sourceRect,
                            [System.Drawing.GraphicsUnit]::Pixel
                        )
                        $graphics.ResetClip()
                    } finally {
                        $clip.Dispose()
                    }
                } else {
                    $graphics.DrawImage(
                        $working,
                        $destinationRect,
                        $sourceRect,
                        [System.Drawing.GraphicsUnit]::Pixel
                    )
                }
            } finally {
                $graphics.Dispose()
            }

            $bitmap.Save($Job.Output, [System.Drawing.Imaging.ImageFormat]::Png)
        } finally {
            $bitmap.Dispose()
        }
        } finally {
            $working.Dispose()
        }
    } finally {
        $source.Dispose()
    }
}

foreach ($job in $jobs) {
    New-RoundedOutput -Job $job
}

$validationErrors = @()
foreach ($job in $jobs) {
    $image = [System.Drawing.Bitmap]::FromFile($job.Output)
    try {
        if ($image.Width -ne 250 -or $image.Height -ne 250) {
            $validationErrors += "$($job.Output): incorrect dimensions"
        }
        if (($image.PixelFormat -band [System.Drawing.Imaging.PixelFormat]::Alpha) -eq 0) {
            $validationErrors += "$($job.Output): missing alpha channel"
        }
        if ($job.Treatment -in @('circle', 'white-circle', 'remove-white-bg')) {
            foreach ($point in @(@(0, 0), @(249, 0), @(0, 249), @(249, 249))) {
                if ($image.GetPixel($point[0], $point[1]).A -ne 0) {
                    $validationErrors += "$($job.Output): expected transparent corner is opaque"
                    break
                }
            }
        }
    } finally {
        $image.Dispose()
    }
}

if ($validationErrors.Count -gt 0) {
    throw "Validation failed:`n$($validationErrors -join "`n")"
}

$unmatched = @($jobs | Where-Object { -not $_.MatchedPattern } | ForEach-Object { $_.InputName })

[pscustomobject]@{
    SourceCount = $files.Count
    OutputCount = $jobs.Count
    OutputDir = $outputPath
    Dimensions = '250x250'
    UnmatchedNames = $unmatched
} | ConvertTo-Json -Depth 3
