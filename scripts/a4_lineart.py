#!/usr/bin/env python3
"""Clean an AI line-art image into a print-ready A4 coloring page.
Usage: a4_lineart.py INPUT OUTPUT.png [--orientation auto|portrait|landscape]
                     [--threshold 160] [--margin-mm 10] [--min-speck 12]
Result: pure black/white PNG, A4 at 300 DPI (2480x3508 or 3508x2480).
"""
import argparse, sys
import numpy as np
from PIL import Image, ImageFilter
from scipy import ndimage

A4 = (2480, 3508)  # portrait px at 300 DPI

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("inp"); ap.add_argument("out")
    ap.add_argument("--orientation", default="auto", choices=["auto", "portrait", "landscape"])
    ap.add_argument("--threshold", type=int, default=160)
    ap.add_argument("--margin-mm", type=float, default=10.0)
    ap.add_argument("--min-speck", type=int, default=12, help="remove black blobs smaller than N px (after scaling)")
    a = ap.parse_args()

    img = Image.open(a.inp)
    if img.mode in ("RGBA", "LA") or "transparency" in img.info:
        img = img.convert("RGBA")
        bg = Image.new("RGBA", img.size, (255, 255, 255, 255))
        img = Image.alpha_composite(bg, img)
    g = img.convert("L")

    w, h = g.size
    orient = a.orientation
    if orient == "auto":
        orient = "landscape" if w > h * 1.05 else "portrait"
    W, H = A4 if orient == "portrait" else (A4[1], A4[0])

    margin = round(a.margin_mm / 25.4 * 300)
    bw, bh = W - 2 * margin, H - 2 * margin
    scale = min(bw / w, bh / h)
    nw, nh = max(1, round(w * scale)), max(1, round(h * scale))
    g = g.resize((nw, nh), Image.LANCZOS).filter(ImageFilter.GaussianBlur(0.6))

    arr = np.array(g) < a.threshold  # True = ink
    if a.min_speck > 0:
        lab, n = ndimage.label(arr)
        if n:
            sizes = ndimage.sum(arr, lab, range(1, n + 1))
            small = np.isin(lab, np.where(sizes < a.min_speck)[0] + 1)
            arr[small] = False

    page = np.full((H, W), 255, np.uint8)
    x0, y0 = (W - nw) // 2, (H - nh) // 2
    page[y0:y0 + nh, x0:x0 + nw] = np.where(arr, 0, 255)

    Image.fromarray(page).convert("1").save(a.out, dpi=(300, 300), optimize=True)

    # QA report
    vals = np.unique(page)
    ink = arr.mean() * 100
    big_black = 0
    lab, n = ndimage.label(arr)
    if n:
        sizes = ndimage.sum(arr, lab, range(1, n + 1))
        # solid filled regions: blobs thicker than ~24 px (normal lines are 4-15 px at 300 DPI)
        eroded = ndimage.binary_erosion(arr, iterations=12)
        big_black = eroded.mean() * 100
    print(f"OK {a.out}: {W}x{H} px, 300 DPI, {orient}, colors={vals.tolist()}, "
          f"ink={ink:.1f}%, solid_black={big_black:.2f}%")
    if ink > 35:
        print("WARN: ink coverage >35% - page too dark/busy for coloring")
    if big_black > 0.3:
        print("WARN: large solid black areas - likely fills/shading, regenerate (or try a lower --threshold)")
    if ink < 1.5:
        print("WARN: very little ink - lines may be too thin, raise --threshold or regenerate")

if __name__ == "__main__":
    main()
