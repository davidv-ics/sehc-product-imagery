"""Read-only inspection of eight local master files. Requires Pillow. Never approves."""
import argparse
import hashlib
import json
from pathlib import Path

from PIL import Image, ImageOps

KEYS = ("studio_primary", "studio_secondary", "studio_tertiary", "interaction_scale",
        "cinematic_wide", "cinematic_close", "material_macro", "dimension_diagram")


def inspect(folder, expected_size=None):
    files = [f for f in folder.iterdir() if f.suffix.lower() in {".png", ".jpg", ".jpeg", ".webp"}]
    errors, records, seen = [], [], {}
    expected = [f"{n:02d}-{key}" for n, key in enumerate(KEYS, 1)]
    for f in files:
        if f.stem not in expected:
            errors.append(f"Unexpected image: {f.name}")
    for pos, stem in enumerate(expected, 1):
        group = [f for f in files if f.stem == stem]
        if len(group) != 1:
            errors.append(f"{stem}: expected 1 file, found {len(group)}")
            continue
        f = group[0]
        try:
            with Image.open(f) as src:
                if getattr(src, "n_frames", 1) != 1:
                    errors.append(f"{stem}: expected a still")
                if src.format != Image.registered_extensions().get(f.suffix.lower()):
                    errors.append(f"{stem}: file extension mismatch")
                im = ImageOps.exif_transpose(src).convert("RGBA")
                w, h = im.size
                pixels = hashlib.sha256(im.tobytes()).hexdigest()
            if w * 5 != h * 4:
                errors.append(f"{stem}: {w}x{h} is not 4:5")
            if expected_size and (w, h) != tuple(expected_size):
                errors.append(f"{stem}: does not match requested dimensions")
            key = (w, h, pixels)
            if key in seen:
                errors.append(f"{stem}: same pixels as {seen[key]}")
            seen[key] = stem
            records.append(dict(position=pos, asset_key=KEYS[pos-1], file=f.name,
                                width=w, height=h, sha256=hashlib.sha256(f.read_bytes()).hexdigest()))
        except (OSError, ValueError, Image.DecompressionBombError, SyntaxError) as exc:
            errors.append(f"{stem}: {exc}")
    return {"files": records, "errors": errors, "approval": "not assessed"}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("folder", type=Path)
    parser.add_argument("--size", type=int, nargs=2, metavar=("WIDTH", "HEIGHT"))
    args = parser.parse_args()
    if not args.folder.is_dir():
        parser.error("Provide a directory containing one selected set.")
    report = inspect(args.folder, args.size)
    print(json.dumps(report, indent=2))
    raise SystemExit(1 if report["errors"] else 0)
