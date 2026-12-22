#!/usr/bin/env python3
"""Generate store icon sizes from icon.svg if a rasterizer is available.

The 1024 App Store icon is flattened onto the brand petroleum colour so it
has no alpha channel (App Store Connect rejects transparent icons).
"""
import shutil, subprocess, sys

sizes = [1024, 512, 192, 180]
tool = shutil.which("rsvg-convert") or shutil.which("convert")
if not tool:
    print("Install librsvg (rsvg-convert) or ImageMagick, then re-run.")
    sys.exit(1)

for size in sizes:
    out = f"icon-{size}.png" if size != 180 else "apple-touch-icon.png"
    if "rsvg" in tool:
        subprocess.run([tool, "-w", str(size), "-h", str(size), "icon.svg", "-o", out], check=True)
    else:
        subprocess.run([tool, "-background", "none", "-resize", f"{size}x{size}", "icon.svg", out], check=True)
    print(out)

try:
    from PIL import Image
except ImportError:
    print("Pillow not installed; icon-1024.png still has alpha - flatten before upload.")
    sys.exit(1)

im = Image.open("icon-1024.png").convert("RGBA")
bg = Image.new("RGBA", im.size, (8, 63, 77, 255))
bg.alpha_composite(im)
bg.convert("RGB").save("icon-1024.png")
print("icon-1024.png flattened (no alpha)")
