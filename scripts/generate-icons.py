#!/usr/bin/env python3
"""Generate store icon sizes from icon.svg if a rasterizer is available."""
import shutil, subprocess, sys
sizes = [1024, 512, 192, 180]
tool = shutil.which("rsvg-convert") or shutil.which("convert")
if not tool:
    print("Install librsvg (rsvg-convert) or ImageMagick, then re-run."); sys.exit(1)
for size in sizes:
    out = f"icon-{size}.png" if size != 180 else "apple-touch-icon.png"
    if "rsvg" in tool:
        subprocess.run([tool, "-w", str(size), "-h", str(size), "icon.svg", "-o", out], check=True)
    else:
        subprocess.run([tool, "-background", "none", "-resize", f"{size}x{size}", "icon.svg", out], check=True)
    print(out)
