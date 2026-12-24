# Frame 08 · the photograph and the numbers have different jobs

The photographer supplies a quiet **4:5 base**. The editor supplies normalised anchors on that exact image revision. The catalogue supplies canonical numeric millimetres, status and revision. The renderer supplies the SVG. None substitutes for another.

## Worked example: the round stand

Use the last panel of the [stand board](../assets/stand.png) as a framing cue only. On a separate production base, mark the widest left and right points on the rim and the vertical limits from top to supporting surface. The relevant measure is diameter, **not** the shorter axis of a perspective ellipse. Reserve an upper band for diameter and a side band for height.

Example contract, **fictional**; never copy these numbers into a catalogue:

```json
{
  "geometry_revision": "demo-r2",
  "measurements": {
    "diameter": {"mm": 300, "status": "verified"},
    "height": {"mm": 145, "status": "approximate"}
  },
  "annotation": {
    "base_id": "demo-08-a1",
    "geometry_revision": "demo-r2",
    "diameter": {"from": [0.20, 0.43], "to": [0.80, 0.43], "line_y": 0.20},
    "height": {"from": [0.50, 0.38], "to": [0.50, 0.70], "line_x": 0.88}
  }
}
```

1. Require current variant, geometry revision and base ID. An absent, stale or mismatched binding holds the diagram. Inspect any changed geometry against photographic proportions.
2. Map normalised points to a shared 4:5 viewBox, e.g. `(x × 800, y × 1000)`. The example diameter line goes from (160,200) to (640,200). Extend to the anchors; add dots or arrowheads and live text. Coordinates position the ink; they never determine the value.
3. Render positive verified values normally and mark approximate ones visibly: **Diameter 300 mm · Height approx. 145 mm**. Suppress unverified or missing numbers, never zero-fill. Missing required dimensions keep the set incomplete. Do not promote an estimate to verified.
4. Marquees use white structure, extension lines, endpoints and labels on black. Derive the diagram proportions from **W then L**, not the visible crop. Include height, eave, ridge or bay spacing only with authoritative data. Show a matching accessible text specification.
5. Pair the base and overlay in the same coordinate space for zoom, swipe and responsive scaling. Check edges at phone size and ensure controls cannot cover values. Changing only a confirmed value should update the SVG and text without retouching the photo; revalidate the binding first. If a new crop moves the endpoints, re-anchor it.

Export a flattened copy only for a separately approved channel that needs it. Never replace the master with the export.

## What a separate measurement layer looks like

![Fictional marquee footprint, white on black, 8 m across the front and 6 m from front to back](../assets/footprint.svg)

The [editable SVG example](../assets/footprint.svg) shows the diagram component on its own, not an extra photograph. Here 8,000 × 6,000 mm becomes 320 × 240 drawing units at 40 units per metre. If length changes to 9,000 mm, the rectangle must become taller than it is wide. Refit both axes at the same scale, reposition the extension lines and update the labels and accessible description together. Do not just change “6” to “9”.
