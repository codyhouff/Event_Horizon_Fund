"""Recover the visible data in Figure 2 of Anthropic WP 2026-04, December 10 PDF.
Optional provenance step. Pass a local copy of the paper as the only argument.
"""
import hashlib
import json
from pathlib import Path
import re
import sys
import zlib

DIGEST = "1794d91beb21ed2e81dcdef7569857fe9d92c4145114c751dc639c974b3ea7ad"
DESTINATION = Path(__file__).resolve().parents[1] / "data" / "anthropic_figure2.json"


def axis(left, x, y):
    # Panel ticks span Jan 2024 to Jan 2031 and 120 to 300 AECI.
    return 2024 + (x - left) * 7 / 125.2533333333, 120 + (y - 15.38) / 0.9


def visible(points):
    """Intersect each increasing path with the top of the plotted region."""
    result = []
    for t, score in points:
        if score >= 300:
            x, y = result[-1]
            result.append((x + (t - x) * (300 - y) / (score - y), 300))
            break
        result.append((t, score))
    assert result[-1][1] == 300
    assert all(x < t and y < score for (x, y), (t, score) in zip(result, result[1:]))
    return result


def simplify(path):
    """Keep bends with vertical error above 0.01 AECI at any source vertex."""
    if len(path) <= 2:
        return path
    (x, y), (t, score) = path[0], path[-1]
    slope = (score - y) / (t - x)
    error, index = max((abs(v - y - slope * (u - x)), i) for i, (u, v) in enumerate(path))
    if error <= 0.01:
        return [path[0], path[-1]]
    return simplify(path[:index + 1])[:-1] + simplify(path[index:])


def compact(points):
    return [[round(t, 7), round(v, 4)] for t, v in points]


def extract(pdf):
    if hashlib.sha256(pdf).hexdigest() != DIGEST:
        raise ValueError("Different paper version. Check axes and PDF objects before extracting.")
    # This specific file stores the three Matplotlib panels in one Flate-compressed form.
    form = pdf.split(b"\n95 0 obj\n", 1)[1].split(b"stream\n", 1)[1]
    drawing = zlib.decompress(form).decode("latin1")
    panels = re.split(r"q (\d+\.\d+) 15\.38 125\.2533333333 162 re W n ", drawing)

    def vertices(index):
        left = float(panels[index])
        stroke = panels[index + 1].split("\nS\n")[0].split("\nh\n")[0]
        return [axis(left, float(x), float(y)) for x, y in
                re.findall(r"\n([\d.-]+) ([\d.-]+) [lm]", stroke)]

    assert [round(vertices(i)[0][1]) for i in [5, 7, 9, 11]] == [150, 200, 250, 300]
    assert abs(vertices(17)[0][0] - 2029) < .003
    data = {}
    for name, outer, inner, median in [("constant", 1, 3, 19), ("rising", 23, 25, 35)]:
        group = {}
        for index, lo, hi in [(outer, "min", "max"), (inner, "q25", "q75")]:
            polygon = vertices(index)
            assert len(polygon) == 4146
            # The path first follows the lower edge, then returns along the upper edge.
            lower, upper = polygon[1:2073], polygon[-1:2073:-1]
            assert all(x == t and y <= v for (x, y), (t, v) in zip(lower, upper, strict=True))
            group[lo] = compact(simplify(visible(lower)))
            group[hi] = compact(simplify(visible(upper)))
        group["median"] = compact(visible(vertices(median)))
        data[name] = group
    data["uneven"] = {key: compact(visible(vertices(i))) for key, i in
                      [("slow2", 47), ("slow10", 49), ("hardest2", 51)]}
    data["pace"] = [compact(vertices(13)), compact(visible(vertices(15)))]
    # Historical circles in this paper use a different data vintage from the main chart.
    x = y = 0
    observations = []
    for dx, dy in re.findall(r"1 0 0 1 ([\d.-]+) ([\d.-]+) cm /M0 Do", panels[22]):
        x += float(dx)
        y += float(dy)
        observations.append(axis(float(panels[21]), x, y))
    assert len(observations) == 18
    data["dots"] = compact(observations)
    return data


if __name__ == "__main__":
    curves = extract(Path(sys.argv[1]).read_bytes())
    DESTINATION.write_text(json.dumps(curves, separators=(",", ":")) + "\n", encoding="utf8")
    print("Extracted Figure 2 to", DESTINATION.name)
