# Running a consistent batch

## Before making a request

Build a private record per product and variant. Keep raw files, consent and restricted sources outside the public skill. A generated style board is a teaching aid, not a physical reference or gallery master.

| Evidence | What it controls | If missing |
|---|---|---|
| Current stock, front and beside a known object | Silhouette, components and scale | Ask for an uncropped front three-quarter view and variant confirmation |
| Opposite view, rear, underside | Hidden construction | Hold only the angles that would need guesses |
| Close detail in neutral light | Material, fastening, true colour | Hold 07; request that junction in focus |
| Verified assembly or lit state | Intended interaction and context | Avoid unsupported operation, accessories and features |
| Current numeric geometry and revision | 08 and any coded size overlay | A blank base may be drafted; hold the measurement layer |
| Usage rights and approval | Which inputs may be supplied to a model or published | Request permission or another source |

A photo of a round cushion is not evidence of the square option. “Baby” is not “Baby Shower”. A longer festoon with the same bulb shape cannot prove a shorter run's spacing or end fittings. If evidence is sparse, say exactly what would unlock the next frame.

## Prompt assembly

Combine **input roles → locked identity → photographic language → one shot → exclusions**. Pin the same identity revision and photographic language across a batch. Never pass a grid as the edit target. Use a rights-cleared individual photograph as the primary reference. Examples are instructions for composition, not equipment specifications.

**Complete example, 04, fictional chair**

> Input A is the stock front and colour authority. B shows the reverse and cushion shape. C is a framing cue only; ignore its product. Photograph one and the same armless gold-finish spindle chair from A and B, with four legs, the exact rail spacing and one pale square cushion. Preserve its corners, side seam, posts, stretchers and sheen. One 4:5 portrait editorial photograph on warm off-white stone. A relaxed hand in a fine neutral sleeve takes the top rail to draw the chair back. Let the thumb disappear behind the rail and the fingers curl over its front. Keep the seat corner and lower rails legible. Large soft light from camera left, credible finger shadows and quiet falloff. Keep the hand secondary. No round pad, bows, tie straps, arms, additional chairs, headlines, logo, watermark or border.

**Short version of the same request** for a model with little prompt space:

> A+B determine the chair; C only framing. One 4:5 photo. Same armless gold spindle chair, four legs, pale square pad, unchanged rail count and seams. Hand lightly curls over crest, thumb behind, seat visible. Warm stone sweep, broad soft left light, attached shadows. No added objects or text.

If the model supports a separate negative field, move exclusions there without removing the positive identity requirements. If it accepts one reference only, choose the best stock view for that angle and describe the style in words. If it cannot maintain the actual item, use it for private style tests only. Do not use a seed as an identity guarantee.

## Transfer a look from one model to another

1. Freeze a small reference pack: approved real front, reverse and macro, plus an approved colour reference and a lighting example. Label roles. Record the model, version if exposed, image settings, input order, crop, aspect ratio and prompt revision.
2. Calibrate with 01, 04 and 07 on the **same item**. These test shape, believable contact and material. Compare with a previously accepted set side by side, first at card size, then at full resolution. Check 05 and 06 as a pair before scaling to outdoor batches.
3. Keep the same floor line, margin family, shadow direction and apparent lens perspective through the studio sequence. Compare a neutral product patch, a dark edge and a highlight against the same source, not against the last generation. Recheck after compression.
4. If an output drifts, change one thing and record it. Do not keep iterating on a bad derivative. Return to the original evidence. Stop on unresolved identity drift or missing evidence; do not exhaust a paid queue trying to infer hidden parts.
5. Expand only after calibration. Where a model cannot deliver exact 4:5, compose with room for a reviewed crop. Never stretch the subject. Recheck the margin and diagram anchors. Confirm target pixels and formats with the delivery brief rather than claiming a universal resolution.

## Targeted repair prompts

| Observation | Next direction |
|---|---|
| Chair has a new rail in 02 | “Restore the rail count and gaps from reverse photo B. Keep the second angle, seat position and lighting.” |
| White frame turned bronze | “Keep the warm background and shadow; neutralise only the frame to match the daylight stock photo.” |
| Fingers merge into the rim | “Rest two fingertips on the top surface, with a narrow contact shadow. Keep the lip continuous.” |
| Wide looks synthetic | “Keep the stand and camera fixed. Break the repeated foliage into irregular leaf clusters, vary blade direction, preserve distant haze. No extra decor.” |
| Close is just a crop | “Move to the other side at table height. Put one leaf between lens and rim; keep the original sun direction and table.” |
| Macro invents stitching | Stop. Obtain the real seam photo, then reference it. Do not prompt for a more persuasive seam. |
| 08 contains measurements | Regenerate a clean plate; rebuild lines and values separately from geometry. |

## Record, inspect and hand off

Use one private manifest per product; preserve the existing schema where supplied. In a queue, iterate one position at a time. Keep attempt history append-only; a new attempt points to its parent. Recommended working path: `variant/attempts/06-cinematic_close/a02`. Keep only **one selected candidate per position** in the inspection folder.

- **Product:** ID, SKU if assigned, name, brand, variant, reference IDs and rights, description, materials, colours, must-preserve and must-not-invent lists, geometry revision, measurement status, shot plan version, 4:5, eight required positions.
- **Attempt:** position, asset key, mission, reference IDs, literal prompt, negatives, model/settings, attempt number and parent, output ID, pixel dimensions, SHA-256, creation time, technical results, fidelity decision, reviewer note and independent publication state for each destination.
- **Review:** identify the exact candidate, for example “Chair C · 06 · a02 — hold: cushion became round. Retain light and camera; restore square pad from B.” Never silently replace an approved frame or copy approvals between variants.

### Optional file check

With Python 3 and Pillow, run `python scripts/check_set.py PATH_TO_SELECTED_FOLDER` from the skill directory. To enforce a brief's pixel size, append e.g. `--size 1600 2000`. Use copies named `01-studio_primary.png` through `08-dimension_diagram.png` using the exact [keys](../SKILL.md), not the source filenames. Recognised extensions: PNG, JPG, JPEG, WebP. The last file is the clean base; keep its SVG separate.

The read-only report checks naming, count of recognised masters, decoding, still format, exact aspect, optional size and identical decoded pixels. Exit 1 means errors. A clean report **does not** verify identity, visual near-duplicates, rights, text, geometry, review or publication. Inspect these separately.

### Review in three passes

1. **Grid:** hide captions. Can another person sort the trio, interaction, wide, close, macro and diagram without guessing? Do 05 and 06 describe the same occasion? Is the subject still legible on a phone?
2. **Evidence:** count parts, trace joins, compare colours, examine every hand, foot, reflection and seam. Scan all masters for stray text. Verify that styling does not imply extras. Check 08 against the live geometry source and the accessible text.
3. **Decision:** mark each as blocked, review required, rejected or human approved. Record the actual decision and any authorised temporary exception separately. Eight files is not eight approvals. Return missing evidence, next action and per-site status. Do not activate a simulator item or change a listing as part of an image task.
