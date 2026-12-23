---
name: standardize-team-icons
description: Standardize individual or batches of team badges, club logos, and sports icons into 250×250 PNG files with approved circular or transparent-background treatment, proportional sizing, cleaned filenames, conservative enhancement, and output validation. Use when the user says 队徽处理, 帮我处理这个队徽, 处理这批队徽, 图标规范, Logo 标准化, 批量重命名, 圆形图标, 透明背景 PNG, 模糊队徽清晰化, or makes a similar sports-icon cleanup request.
---

# Standardize Team Icons

Preserve the official design. Never redraw, reinterpret, recolor, translate, or remove meaningful text and symbols.

## Inspect inputs

1. List all source PNG files.
2. Check dimensions, alpha channels, naming patterns, duplicates, and filename collisions.
3. Visually inspect representative files and every ambiguous file.
4. Assign one treatment to each icon:
   - `white-circle`: The logo contains surrounding text or needs contrast. Place the complete design on a white circular base.
   - `circle`: The source has its own square or rectangular background. Crop that background to a circle.
   - `badge`: The file contains only the badge without extra surrounding text. Preserve the badge silhouette on transparency; do not add a circle.
   - `remove-white-bg`: The badge is surrounded by an opaque white canvas. Remove only near-white pixels connected to the canvas edge, then preserve the badge silhouette on transparency.
5. Ask only when a treatment remains genuinely ambiguous after inspection.

Read [references/icon-standard.md](references/icon-standard.md) for classification and quality rules.

## Process safely

- Always output exactly 250×250 px PNG.
- Scale proportionally. Never stretch or squash.
- Crop unnecessary outer whitespace while preserving the complete badge subject.
- Maximize the effective content area so the badge fills the canvas as much as possible, remains proportional, and is optically centered.
- Do not crop stars, crowns, text, shields, or other meaningful details.
- Preserve transparency for `badge`; require transparent outer corners for circular treatments.
- For `remove-white-bg`, never delete white globally. Remove only border-connected near-white background pixels. Preserve all enclosed or badge-internal white text, borders, symbols, patterns, and decoration.
- If the outer white background touches a meaningful white part of the badge without a visible separating boundary, treat the result as ambiguous and preserve the original pixels instead of risking deletion.
- Write to a new output folder by default.
- Never overwrite source files unless the user explicitly requests replacement.

For repeatable batches, create a UTF-8 CSV manifest with:

```csv
filename,treatment,padding
2610_Olympiacos_GRE.png,badge,0
example-with-text_ENG.png,white-circle,0
example-with-background_ESP.png,circle,0
example-with-white-canvas_ITA.png,remove-white-bg,0
```

Run:

```powershell
.\scripts\process-team-icons.ps1 `
  -SourceDir "<source-folder>" `
  -OutputDir "<output-folder>" `
  -Manifest "<manifest.csv>"
```

If no manifest is supplied, the script uses `badge` treatment for every file. Do not rely on that default when the batch contains mixed styles.

Use `padding=0` by default. Add a safety margin only when a specific badge would otherwise be clipped.

## Rename

Convert filenames matching:

`<numeric-id>_<team-name>_<country-code>.png`

to:

`<team-name>.png`

Example: `2610_Olympiacos_GRE.png` → `Olympiacos.png`.

- Remove only the leading numeric ID and trailing three-letter country/region code.
- Also tolerate a trailing copy number after the country code.
- Preserve spaces, punctuation, dots, hyphens, accents, and Unicode characters.
- Stop before writing if two inputs resolve to the same output name.
- Preserve an unmatched basename and report it instead of guessing.

## Handle blurry logos

1. Identify only files with visible blur, aliasing, compression noise, soft outlines, or unreadable fine details. Do not sharpen already-clean logos.
2. Prefer the exact same official or authoritative higher-resolution artwork when internet lookup is requested or permitted.
3. Otherwise use non-generative restoration:
   - remove compression noise conservatively;
   - rebuild smoother antialiased edges with high-quality resampling;
   - apply restrained edge sharpening;
   - improve text, pattern, and texture legibility without inventing detail.
4. Keep the original structure, proportions, colors, typography, symbols, and style unchanged.
5. Compare enhanced and source images at 100% and on both light and dark backgrounds.
6. Reject results with halos, stair-stepping, oversharpening, invented detail, distorted lettering, shifted colors, changed line weight, or damaged transparency.
7. If missing detail cannot be recovered deterministically, report it and use a verified higher-resolution source instead of guessing.
8. If any original detail cannot be identified accurately, preserve its original shape. Never invent or reconstruct new text, textures, patterns, ornaments, or decorative elements.

Do not use generative image editing to recreate an official logo.

## Validate

After processing, verify:

- Output count matches the expected input count.
- Every image is a valid 250×250 PNG.
- Required alpha channels are present.
- Circular outputs have transparent outer corners.
- `remove-white-bg` outputs have transparent outer corners and retain every internal white element.
- No image is stretched, clipped, visibly off-center, or unintentionally padded.
- Filenames have been cleaned correctly and are unique.
- Source files remain unchanged.

Visually inspect a contact sheet or representative outputs before delivery. Report the output directory, file count, dimensions, naming rule, and any exceptions.
