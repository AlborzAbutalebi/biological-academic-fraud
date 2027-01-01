"""Compare all 20 ordered pairs of Figure 7A origin images in He et al. (2025).

Run audit.py first to cache the source PDF. Use the same trimmed 319 × 209
fields as skin-check.md. For each pair rotate the source around (287, 104)
from −3° through +3° in 0.25° steps. Take a 54 × 189 strip six pixels from
its right edge, then search every integer translation fitting the target.
Report the highest normalized correlation and target top-left coordinates
(zero-based) separately for grayscale and grayscale minus Gaussian blur
(σ = 4 pixels). OpenCV positive angles are counterclockwise. This is a
post-discovery robustness check. Optimized scores are descriptive.
"""
import csv
import hashlib
from itertools import permutations
from pathlib import Path

import cv2 as cv
import numpy as np
import pymupdf


def load_fields():
    pdf = Path("/tmp/skin/article.pdf")
    expected = "943f91c864e33d8da8048d997feffb5fdf3b66a5ef78a094951b9b97de149b45"
    if hashlib.sha256(pdf.read_bytes()).hexdigest() != expected:
        raise ValueError("Unexpected PDF version. Verify the figure coordinates.")
    with pymupdf.open(pdf) as doc:
        data = doc.extract_image(101)["image"]
    image = cv.imdecode(np.frombuffer(data, np.uint8), cv.IMREAD_GRAYSCALE)
    starts = {"Con": 115, "GA": 463, "CGA": 810, "EGA": 1158, "CEGA": 1501}
    return {name: image[62:271, x:x + 319].astype(np.float32)
            for name, x in starts.items()}


def optimize(source, target):
    candidates = []
    for quarter_degrees in range(-12, 13):
        angle = quarter_degrees / 4
        matrix = cv.getRotationMatrix2D((287, 104), angle, 1.0)
        rotated = cv.warpAffine(source, matrix, (319, 209))
        strip = rotated[10:-10, -60:-6]
        scores = cv.matchTemplate(target, strip, cv.TM_CCOEFF_NORMED)
        _, best, _, (x, y) = cv.minMaxLoc(scores)
        candidates.append((best, angle, x, y))
    return max(candidates)


def main():
    gray = load_fields()
    detail = {name: field - cv.GaussianBlur(field, (0, 0), 4)
              for name, field in gray.items()}
    rows = []
    for source, target in permutations(gray, 2):
        raw = optimize(gray[source], gray[target])
        highpass = optimize(detail[source], detail[target])
        rows.append((source, target, *raw, *highpass))
    with Path(__file__).with_name("optimized.csv").open("w", newline="") as out:
        writer = csv.writer(out)
        writer.writerow(["source", "target", "gray_r", "gray_angle_deg",
                         "gray_x", "gray_y", "highpass_r", "highpass_angle_deg",
                         "highpass_x", "highpass_y"])
        writer.writerows(sorted(rows, key=lambda row: row[2], reverse=True))


if __name__ == "__main__":
    main()
