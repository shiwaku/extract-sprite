import json
from pathlib import Path
from PIL import Image

def extract(png_path, json_path, out_dir):
    out_dir = Path(out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)

    img = Image.open(png_path).convert("RGBA")
    meta = json.load(open(json_path, encoding="utf-8"))

    for name, m in meta.items():
        x, y, w, h = m["x"], m["y"], m["width"], m["height"]
        # 画像から切り出し
        icon = img.crop((x, y, x + w, y + h))
        icon.save(out_dir / f"{name}.png")

    print(f"Extracted {len(meta)} icons -> {out_dir}")

if __name__ == "__main__":
    extract("std.png", "std.json", "out/std")
    extract("std@2x.png", "std@2x.json", "out/std@2x")
