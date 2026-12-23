# Team icon standard

## Fixed output

- Format: PNG
- Canvas: exactly 250×250 px
- Scaling: proportional; maximize the effective badge area
- Position: optically centered after cropping unnecessary outer whitespace
- Default behavior: non-destructive output to a new folder

## Whitespace and framing

- Detect the effective content boundary from transparency and visual inspection.
- Crop unnecessary transparent or empty outer whitespace.
- Preserve the complete badge subject, including stars, crowns, text, outlines, and antialiased edges.
- Scale the cropped subject proportionally to the largest size that fits the 250×250 canvas.
- Center the result optically and use the canvas area fully.
- Use no added padding by default. Add only the minimum safety margin needed to avoid clipping meaningful details.

## Treatment rules

### `white-circle`

Use when the source contains meaningful text around or below the badge, or when the design lacks contrast on transparency.

- Keep the complete design.
- Add a clean white circular base.
- Leave transparent pixels outside the circle.
- Use padding sufficient to keep text readable and inside the circle.

### `circle`

Use when the source already has a square or rectangular colored background.

- Clip the existing background to a centered circle.
- Keep the logo centered.
- Do not add another color behind it.
- Leave transparent pixels outside the circle.

### `badge`

Use when only the badge is present and there is no unrelated surrounding text.

- Preserve the original silhouette.
- Keep the surrounding canvas transparent.
- Do not force the badge into a circle.
- Check whether apparent black or white backgrounds are merely viewer previews.

### `remove-white-bg`

Use when an opaque white or near-white canvas surrounds the badge.

- Remove only white or near-white pixels that are connected to the outer edge of the source canvas.
- Use border-seeded flood fill or an equivalent connected-component method. Never make every white pixel transparent.
- Preserve all white content inside the badge, including lettering, outlines, shield fields, symbols, highlights, patterns, and decoration.
- Preserve antialiased badge edges; use a conservative near-white threshold and reject outputs with white-edge erosion or halos.
- If the outside background and a meaningful white badge element form one uninterrupted region, do not automate the removal. Preserve the original or request review.
- After removal, crop the resulting transparent outer whitespace, scale proportionally, maximize the complete badge, and optically center it on the 250×250 canvas.
- Validate against the source on light, dark, and checkerboard backgrounds.

## Quality rules

- Preserve official colors, text, symbols, proportions, and orientation.
- Do not remove stars, crowns, dates, initials, or club wording.
- Do not confuse transparent pixels with black pixels.
- Avoid aggressive sharpening and edge halos.
- Prefer an authoritative high-resolution source over synthetic reconstruction.
- Treat web replacement as an exception and record the source URL.

## Low-resolution restoration

Use restoration only when visual inspection confirms blur, jagged edges, compression artifacts, or degraded small details.

Target:

- improve apparent sharpness and usable resolution;
- make badge outlines and linework cleaner;
- improve legibility of existing text, patterns, and textures;
- approach clean vector-like edges without tracing, redrawing, or inventing content;
- remove compression noise, soft edge bleed, and visible distortion where deterministic correction is possible.

Constraints:

- preserve the exact logo structure, proportions, palette, typography, symbols, and style;
- do not redesign, recolor, retype, simplify, or add absent elements;
- when a source detail cannot be identified accurately, preserve its original shape rather than interpreting it;
- never invent new lettering, textures, patterns, ornaments, or decorative elements;
- do not promise recovery of detail that is not present in the source;
- do not use generative reconstruction for official marks;
- prefer the exact official high-resolution artwork when local restoration is insufficient.

Validate enhanced files against the originals at 100% scale. Keep the original when enhancement introduces halos, false detail, color shifts, malformed letters, or thicker/thinner outlines.

## Naming

Expected source pattern:

`<numeric-id>_<team-name>_<three-letter-country-code>.png`

Output:

`<team-name>.png`

Keep the team name exactly as written, including Unicode characters.
