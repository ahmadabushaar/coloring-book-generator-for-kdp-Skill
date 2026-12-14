---
name: coloring-page-studio
description: "Printable adult coloring pages and books - A4, 300 DPI, pure black line art, no text, no shading - including publishing and selling on Amazon KDP. Use for any request to make a coloring page, coloring book, صفحة تلوين, صور تلوين, دفتر تلوين, Malvorlage or Ausmalbild, even when only a topic is given, and for KDP cover, spine, listing, price or publishing of a coloring book."
---

# Coloring Page Studio

Produces print-ready coloring pages for ADULTS: A4 (portrait or landscape by subject), 300 DPI,
white background, pure black outlines only. Then, if asked, combines pages into one PDF book.

## Approvals
- Every generation or re-generation batch that spends image-generation credits (free or paid) is shown with its cost and the remaining balance first, and waits for the user's written OK on that batch: credits are money.
- Publishing on Amazon and any paid ads always wait for the user's explicit OK.

## Fixed rules (never break, never relax)
- Audience: adults. Rich but colorable detail; closed shapes; no tiny cells under ~3 mm.
- NO text of any kind on the page: no title, letters, numbers, signature, watermark, logo.
- NO shading, hatching, stippling, gray, gradients, solid black fills. Only outlines.
- White background. Black lines, thick and clean, uniform weight.
- No copyrighted characters, brands or logos; no reproduction of an existing artwork.
- Do not add pages, extras or decorations the user did not ask for.

## Workflow

### 1. Topic
Take the subject from the user's message (e.g. "mandala owl", "Damascus old street", "flower garden").
If none is given, ask for it in one short question. Choose orientation: tall subjects (person, animal,
tower, vase) -> portrait 3:4; wide scenes (landscape, street, panorama) -> landscape 4:3.

### 2. Generate (Higgsfield connector)
- Load `mcp__Higgsfield__generate_image` and `mcp__Higgsfield__models_explore` via ToolSearch.
- Model: `models_explore` action `list`, type `image`; use the default model unless the user named one.
  Check its aspect_ratios with action `get`; use 3:4 (portrait) or 4:3 (landscape), nearest available.
- Before every generation batch (first try or regeneration) call `estimate_image_cost` and the balance, show both, and wait for the user's written «موافق» on that batch (credits are money).
- Use count 2 (two variants) only if the user wants options; default count 1.
- Prompt template (English, fill {SUBJECT}):

```
Adult coloring book page, {SUBJECT}. Clean black line art on a pure white background, bold uniform
outlines, crisp closed shapes, intricate but open areas suitable for coloring with pencils or markers,
balanced composition that fills the page with a small white margin. Strictly no shading, no hatching,
no stippling, no gray tones, no gradients, no solid black fills, no color. No text, no letters,
no numbers, no title, no signature, no watermark, no logo, no border frame. Vector-style ink outlines,
high resolution, print-ready.
```

### 3. Get the image file
The workspace shell cannot download from Higgsfield. Ask the user to do ONE of:
- download the generated PNG and attach it to the chat, or
- save it into a folder on his PC connected to this chat (then use `device_stage_files`).

### 4. Clean and fit to A4 (script below)
On first use in a session, write the two scripts from the "Scripts" section to
`/home/claude/coloring/scripts/` (pip install numpy pillow scipy --break-system-packages if missing). Then:

```
python3 /home/claude/coloring/scripts/a4_lineart.py INPUT.png OUT/page-01.png
```
Options: `--orientation portrait|landscape` (default auto from image shape), `--threshold 160`
(higher = keeps fainter lines), `--margin-mm 10`, `--min-speck 12` (removes dust dots).

### 5. QA (mandatory, every page)
- Read the script output: must say `colors=[0, 255]` and 2480x3508 or 3508x2480 at 300 DPI.
- Any `WARN` line = page fails. Every regeneration is a new generation batch: cost and balance first, then «موافق» (step 2). Fixes: solid black/shading -> regenerate with the prompt plus
  "absolutely no filled black areas"; too dark/busy -> regenerate simpler; too little ink -> raise --threshold.
- Open the PNG with Read and check visually: no text/letters anywhere, no shading, lines closed,
  nothing cut at the edges. If text appears, regenerate - never just erase it unless it is a tiny isolated mark.

### 6. Deliver
- Single page: send the PNG with SendUserFile (it is the print file).
- Book: `python3 /home/claude/coloring/scripts/make_book.py OUT/Book.pdf OUT/page-*.png`
  Add `--blank-backs` only if the user asks for blank backs (single-sided coloring against marker bleed).
  Send the PDF with SendUserFile.

## Scripts

### a4_lineart.py
```python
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
```

### make_book.py
```python
#!/usr/bin/env python3
"""Combine cleaned A4 pages into one print PDF.
Usage: make_book.py OUT.pdf page1.png page2.png ... [--blank-backs]
--blank-backs inserts an empty page after each image (single-sided coloring, no bleed-through).
"""
import sys
from PIL import Image
args = sys.argv[1:]
blank = "--blank-backs" in args
args = [x for x in args if x != "--blank-backs"]
out, files = args[0], args[1:]
pages = []
for f in files:
    im = Image.open(f).convert("1")
    pages.append(im)
    if blank:
        pages.append(Image.new("1", im.size, 1))
pages[0].save(out, save_all=True, append_images=pages[1:], resolution=300)
print(f"OK {out}: {len(pages)} pages")
```
