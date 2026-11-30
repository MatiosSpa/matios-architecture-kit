"""Apply the readable, portrait-oriented sample layouts without changing libraries.

Coordinates are absolute canvas positions. Parent relationships and native
shapes remain intact; child geometry is converted back to parent coordinates.
Running the script again produces the same output.
"""
from pathlib import Path
from sample_catalog import sample_paths
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]

# Stable sample cell IDs, shared by the three languages and both themes.
# A pair positions a component; four values also resize a boundary.
LAYOUTS = {
    "multitier-web": {
        "7": (32, 160), "21": (350, 160), "4": (318, 110, 286, 250),
        "5": (8, 420, 930, 270), "37": (32, 480), "58": (350, 480), "71": (668, 480),
        "6": (318, 760, 620, 270), "94": (668, 820), "110": (350, 820),
    },
    "batch-integration": {
        "5": (32, 150), "4": (8, 420, 930, 640), "23": (32, 490),
        "42": (350, 490), "55": (668, 490), "68": (668, 820),
        "85": (350, 820), "96": (32, 820), "113": (350, 1180),
    },
    "clean-architecture": {
        "5": (32, 160), "21": (350, 160), "36": (668, 160),
        "4": (318, 430, 620, 270), "52": (668, 490), "70": (350, 490), "82": (32, 490),
    },
    "hexagonal": {
        "5": (32, 160), "21": (350, 160), "4": (8, 420, 930, 270),
        "36": (32, 480), "52": (350, 480), "70": (668, 480),
        "86": (668, 820), "101": (350, 820),
    },
    "high-availability": {
        "6": (32, 150), "27": (350, 150), "4": (8, 420, 612, 1270),
        "48": (32, 490), "61": (32, 820), "74": (350, 1150), "87": (350, 1480),
        "5": (650, 420, 288, 640), "103": (668, 490), "119": (668, 820),
    },
    "microservices-events": {
        "6": (32, 150), "20": (350, 150), "4": (8, 420, 612, 1000),
        "36": (32, 490), "54": (32, 820), "72": (350, 650), "98": (350, 1150),
        "5": (650, 420, 288, 640), "115": (668, 490), "131": (668, 820),
    },
    "perimeter-security": {
        "6": (32, 150), "4": (8, 420, 612, 270), "21": (32, 480), "38": (350, 480),
        "5": (8, 760, 930, 600), "58": (350, 820), "74": (668, 820),
        "90": (350, 1150), "103": (668, 1150),
    },
    "c1-system-context": {"3": (32, 130), "23": (552, 130), "47": (552, 480)},
    "c2-container": {
        "3": (32, 125), "23": (8, 450, 958, 650), "24": (32, 520),
        "46": (552, 520), "65": (552, 840), "87": (32, 840), "110": (32, 1220),
    },
    "c3-component": {
        "3": (32, 125), "25": (8, 450, 958, 650), "26": (32, 520),
        "45": (552, 520), "74": (552, 840), "98": (32, 840), "123": (32, 1220),
    },
    "c4-code-uml": {"3": (32, 130), "7": (32, 480), "11": (552, 480)},
    "deployment-diagram": {
        "46": (48, 125), "3": (8, 450, 958, 450), "4": (24, 520, 926, 355),
        "5": (48, 600), "24": (544, 600),
    },
    "dynamic-diagram": {"3": (32, 130), "23": (552, 130), "45": (552, 520), "64": (32, 520)},
    "system-landscape": {"3": (32, 130), "23": (552, 130), "47": (552, 480), "74": (32, 480)},
}

# Explicit routing for relationships that cross rows. Endpoints remain native
# and reconnectable. Side names: left, right, top, bottom.
ROUTES = {
    "multitier-web": {
        "127": ("bottom", "left", [(461, 390), (0, 390), (0, 570)]),
        "131": ("bottom", "left", [(779, 730), (300, 730), (300, 910)]),
    },
    "batch-integration": {"128": ("bottom", "left", [(143, 390), (0, 390), (0, 580)])},
    "hexagonal": {"118": ("bottom", "left", [(461, 390), (0, 390), (0, 570)])},
    "perimeter-security": {"119": ("bottom", "left", [(143, 390), (0, 390), (0, 570)])},
    "clean-architecture": {"105": ("top", "bottom", [(143, 390), (779, 390)])},
    "microservices-events": {
        "148": ("bottom", "left", [(461, 390), (0, 390), (0, 580)]),
        "149": ("bottom", "left", [(461, 360), (-30, 360), (-30, 910)]),
        "150": ("right", "left", [(302, 580), (302, 740)]),
        "151": ("left", "top", [(286, 740), (286, 780), (143, 780)]),
    },
    "high-availability": {
        "148": ("bottom", "left", [(461, 390), (0, 390), (0, 580)]),
        "149": ("bottom", "left", [(461, 360), (-30, 360), (-30, 910)]),
        "151": ("right", "left", [(302, 910), (302, 740), (638, 740), (638, 580)]),
        "153": ("top", "right-low", [(461, 1100), (580, 1100), (580, 700), (286, 700), (286, 625)]),
        "154": ("left", "bottom", [(143, 1240)]),
    },
    "dynamic-diagram": {
        "87": ("bottom-right", "top-right", []),
        "89": ("top-left", "bottom-left", []),
    },
    "c2-container": {"129": ("bottom", "left", [(227, 400), (0, 400), (0, 626.5)])},
    "c3-component": {"145": ("bottom", "left", [(227, 400), (0, 400), (0, 626.5)])},
    "deployment-diagram": {"73": ("bottom", "left", [(243, 400), (0, 400), (0, 706.5)])},
    "system-landscape": {"95": ("bottom", "top", [(747, 412), (227, 412)])},
}
SIDES = {"left": (0, .5), "right": (1, .5), "right-low": (1, .75), "top": (.5, 0), "bottom": (.5, 1),
         "top-left": (.2, 0), "bottom-left": (.2, 1), "top-right": (.8, 0), "bottom-right": (.8, 1)}


def style(cell):
    return dict(part.split("=", 1) if "=" in part else (part, "")
                for part in cell.get("style", "").split(";") if part)


def set_style(cell, values):
    cell.set("style", ";".join(f"{k}={v}" if v != "" else k for k, v in values.items()) + ";")


def number(value):
    return f"{float(value):.4f}".rstrip("0").rstrip(".")


def layout(path):
    tree = ET.parse(path)
    model = tree.find("./diagram/mxGraphModel")
    # Dark examples already contain their final colors; do not invert them again.
    model.set("adaptiveColors", "none")
    cells = {}
    for node in model.find("root"):
        cell = node if node.tag == "mxCell" else node.find("mxCell")
        if cell is not None:
            cells[node.get("id") or cell.get("id")] = cell
    slug = path.parent.parent.name
    if slug == "bendable-connectors":
        for cell in cells.values():
            if cell.get("edge") == "1":
                s = style(cell); s["fontSize"] = "17"; s["strokeWidth"] = "2.5"
                set_style(cell, s)
    else:
        positions = LAYOUTS[slug]
        groups = {i: c for i, c in cells.items() if "group" in style(c)}
        legend = next((i for i, c in groups.items() if float(c.find("mxGeometry").get("width")) not in (148, 222, 260, 390)), None)
        for i, group in groups.items():
            if i == legend:
                continue
            geometry = group.find("mxGeometry")
            target_width = 222 if float(geometry.get("width")) in (148, 222) else 390
            factor = target_width / float(geometry.get("width"))
            descendants = {i}
            while True:
                expanded = descendants | {k for k, c in cells.items() if c.get("parent") in descendants}
                if expanded == descendants:
                    break
                descendants = expanded
            for k in descendants:
                c = cells[k]; g = c.find("mxGeometry")
                for attr in ("x", "y", "width", "height"):
                    if g is not None and attr in g.attrib and not (k == i and attr in ("x", "y")):
                        g.set(attr, number(float(g.get(attr)) * factor))
                s = style(c)
                for attr in ("fontSize", "strokeWidth", "spacing", "spacingLeft", "startSize"):
                    if attr in s:
                        s[attr] = number(float(s[attr]) * factor)
                set_style(c, s)
        # Resize boundaries before positioning their children.
        for i, pos in positions.items():
            c = cells[i]; g = c.find("mxGeometry")
            parent_pos = positions.get(c.get("parent"), (0, 0))
            g.set("x", number(pos[0] - parent_pos[0])); g.set("y", number(pos[1] - parent_pos[1]))
            if len(pos) == 4:
                g.set("width", number(pos[2])); g.set("height", number(pos[3]))
                s = style(c); s.update(fontSize="18", startSize="42", spacingLeft="14", strokeWidth="2")
                set_style(c, s)
        # Avoid the invisible 1450px title box expanding every export.
        for i, c in cells.items():
            if c.get("parent") == "1" and "text" in style(c) and i not in positions:
                g = c.find("mxGeometry"); s = style(c)
                g.set("x", "24"); g.set("width", "918")
                if i == "2":
                    g.set("y", "16"); g.set("height", "62"); s["fontSize"] = "26"
                else:
                    g.set("y", "78"); g.set("height", "48"); s["fontSize"] = "17"
                s.update(whiteSpace="wrap", verticalAlign="top", spacing="0")
                set_style(c, s)
        if legend:
            bottom = max(pos[1] + (pos[3] if len(pos) == 4 else float(cells[i].find("mxGeometry").get("height"))) for i, pos in positions.items())
            lg = cells[legend].find("mxGeometry")
            lg.attrib.update(x="24", y=number(bottom + 48), width="918", height="116")
            for c in cells.values():
                if c.get("parent") != legend:
                    continue
                g = c.find("mxGeometry"); s = style(c)
                if "text" not in s:
                    g.attrib.update(x="0", y="0", width="918", height="116")
                elif s.get("fontStyle") == "1":
                    g.attrib.update(x="16", y="12", width="886", height="26"); s["fontSize"] = "18"
                else:
                    g.attrib.update(x="16", y="44", width="886", height="60"); s["fontSize"] = "16.5"
                s["spacing"] = "0"; set_style(c, s)
        for i, c in cells.items():
            if c.get("edge") != "1":
                continue
            s = style(c); s.update(fontSize="17", strokeWidth="2.5", whiteSpace="wrap")
            g = c.find("mxGeometry")
            for child in list(g):
                if child.get("as") in ("points", "offset"):
                    g.remove(child)
            route = ROUTES.get(slug, {}).get(i)
            source, target = c.get("source"), c.get("target")
            a, b = positions[source], positions[target]
            ga, gb = cells[source].find("mxGeometry"), cells[target].find("mxGeometry")
            dx = b[0] + float(gb.get("width")) / 2 - a[0] - float(ga.get("width")) / 2
            dy = b[1] + float(gb.get("height")) / 2 - a[1] - float(ga.get("height")) / 2
            if route:
                exit_side, entry_side, points = route
            elif abs(dx) > abs(dy):
                exit_side, entry_side, points = ("right", "left", []) if dx > 0 else ("left", "right", [])
            else:
                exit_side, entry_side, points = ("bottom", "top", []) if dy > 0 else ("top", "bottom", [])
            for prefix, side in (("exit", exit_side), ("entry", entry_side)):
                s[prefix + "X"], s[prefix + "Y"] = map(number, SIDES[side])
                s[prefix + "Dx"] = s[prefix + "Dy"] = "0"
            if points:
                array = ET.SubElement(g, "Array", {"as": "points"})
                for x, y in points:
                    ET.SubElement(array, "mxPoint", {"x": number(x), "y": number(y)})
            # Long relationship labels wrap in the gap, not over components.
            s["labelWidth"] = "118" if abs(dy) < 5 else "240"
            if slug == "dynamic-diagram" and i in ("87", "89"):
                s["labelWidth"] = "170"
            if abs(dy) < 5:
                ET.SubElement(g, "mxPoint", {"x": "0", "y": "-44", "as": "offset"})
            g.set("x", "0"); g.set("y", "0")
            if (slug, i) in (("c2-container", "129"), ("c3-component", "145"), ("deployment-diagram", "73")):
                g.set("x", "-0.4")
                ET.SubElement(g, "mxPoint", {"x": "30", "y": "0", "as": "offset"})
            set_style(c, s)
    if path.parent.name == "dark":
        # Brighter text variants preserve semantic colors on dark card fills.
        colors = {"#2563eb": "#93C5FD", "#7951c6": "#C4B5FD", "#008c77": "#6EE7B7",
                  "#007fa5": "#67E8F9", "#0891b2": "#67E8F9", "#64748b": "#CBD5E1", "#cd4c54": "#FDA4AF", "#c17b18": "#FCD34D"}
        for cell in cells.values():
            s = style(cell)
            if s.get("fontColor", "").lower() in colors:
                s["fontColor"] = colors[s["fontColor"].lower()]
                set_style(cell, s)
    model.set("pageWidth", "1024")
    model.set("pageHeight", "1800")
    data = ET.tostring(tree.getroot(), encoding="utf-8", xml_declaration=True) + b"\n"
    path.write_bytes(data)
    path.with_suffix(".xml").write_bytes(data)


def main():
    paths = sample_paths()
    for path in paths:
        layout(path)
    print(f"Updated {len(paths)} native samples and matching XML files.")


if __name__ == "__main__":
    main()
