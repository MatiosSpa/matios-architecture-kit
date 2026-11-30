"""Export readable SVG and high-density PNG samples with Draw.io Desktop.

All exports are staged and checked before replacing repository images. Plain
text export avoids SVG foreignObject fallbacks in image viewers such as GitHub.
Only the temporary export copies normalize HTML labels; native files stay intact.
"""
import argparse
from sample_catalog import sample_paths, FAMILIES, THEMES
from html.parser import HTMLParser
import os
from pathlib import Path
import re
import struct
import subprocess
import tempfile
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]


class PlainLabel(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.parts = []

    def handle_starttag(self, tag, attrs):
        if tag.lower() == "br":
            self.parts.append("\n")
        elif tag.lower() in ("div", "p") and self.parts and not self.parts[-1].endswith("\n"):
            self.parts.append("\n")

    def handle_data(self, data):
        self.parts.append(data)


def plain_label(value):
    parser = PlainLabel()
    parser.feed(value)
    return "".join(parser.parts)


def wrap_label(value, width, size, bold=False):
    """Use explicit line breaks so SVG text never becomes a bitmap fallback."""
    from PIL import ImageFont
    font = None
    for name in (("arialbd.ttf", "DejaVuSans-Bold.ttf") if bold else ("arial.ttf", "DejaVuSans.ttf")):
        try:
            font = ImageFont.truetype(name, size=round(size * 4))
            break
        except OSError:
            pass
    if font is None:
        raise RuntimeError("Install Arial or DejaVu Sans before exporting sample labels")
    lines = []
    for paragraph in value.split("\n"):
        line = ""
        for word in paragraph.split():
            candidate = (line + " " + word).strip()
            if line and font.getlength(candidate) / 4 > width:
                lines.append(line)
                line = word
            else:
                line = candidate
        lines.append(line)
    return "\n".join(lines)


def prepare_source(source, destination):
    tree = ET.parse(source)
    for cell in tree.iter("mxCell"):
        styles = cell.get("style", "")
        settings = dict(part.split("=", 1) for part in styles.split(";") if "=" in part)
        value = cell.get("value")
        if value:
            value = plain_label(value) if settings.get("html") == "1" else value
            if settings.get("whiteSpace") == "wrap":
                geometry = cell.find("mxGeometry")
                width = float(settings.get("labelWidth", geometry.get("width", "240")))
                width -= 2 * float(settings.get("spacing", "2")) + float(settings.get("spacingLeft", "0"))
                value = wrap_label(value, width, float(settings.get("fontSize", "12")), int(settings.get("fontStyle", "0")) & 1)
            cell.set("value", value)
        cell.set("style", re.sub(r"whiteSpace=wrap(?=;|$)", "whiteSpace=nowrap", styles.replace("html=1", "html=0")))
    tree.write(destination, encoding="utf-8", xml_declaration=True)


def check_image(path, fmt):
    if fmt == "png":
        data = path.read_bytes()
        if len(data) < 1000 or data[:8] != b"\x89PNG\r\n\x1a\n":
            raise ValueError(f"Invalid PNG: {path}")
        width, height = struct.unpack(">II", data[16:24])
        if width < 2000 or height < 500:
            raise ValueError(f"Unexpected PNG dimensions {width}x{height}: {path}")
        return width, height
    root = ET.parse(path).getroot()
    if root.tag != "{http://www.w3.org/2000/svg}svg":
        raise ValueError(f"Invalid SVG: {path}")
    if any(e.tag.rsplit("}", 1)[-1] in ("foreignObject", "script", "image") for e in root.iter()):
        raise ValueError(f"SVG contains non-vector or unsupported content: {path}")
    return root.get("width"), root.get("height")


def preserve_svg_background(path, source):
    """Keep light and dark diagrams readable on any hosting page background."""
    background = ET.parse(source).find("./diagram/mxGraphModel").get("background", "#FFFFFF")
    if background == "none":
        background = "#FFFFFF"
    namespace = "http://www.w3.org/2000/svg"
    ET.register_namespace("", namespace)
    ET.register_namespace("xlink", "http://www.w3.org/1999/xlink")
    tree = ET.parse(path)
    root = tree.getroot()
    for element in list(root):
        if element.get("id") == "matios-background":
            root.remove(element)
    x, y, width, height = root.get("viewBox").split()
    root.insert(0, ET.Element("{" + namespace + "}rect", {
        "id": "matios-background", "x": x, "y": y, "width": width, "height": height, "fill": background,
    }))
    root.set("style", f"background-color: {background}; color-scheme: only light;")
    for element in root.iter():
        if element.get("font-family") in ("Helvetica", "Arial"):
            element.set("font-family", "Arial, Helvetica, sans-serif")
        elif element.get("font-family") == "Consolas":
            element.set("font-family", "Consolas, Liberation Mono, monospace")
    tree.write(path, encoding="utf-8", xml_declaration=True)


def export(exe, paths, png_scale=3, png_border=16, validate_output=None):
    with tempfile.TemporaryDirectory(prefix="matios-drawio-export-") as temporary:
        stage = Path(temporary)
        source_dir = stage / "source"
        source_dir.mkdir()
        names = {}
        for index, path in enumerate(paths):
            name = f"{index:04d}__{path.parent.name}"
            names[name] = path
            prepare_source(path, source_dir / (name + ".drawio"))
        for fmt in ("svg", "png"):
            output_dir = stage / fmt
            output_dir.mkdir()
            command = [exe, "--export", "--format", fmt, "--scale", str(png_scale if fmt == "png" else 1)]
            if fmt == "svg" or png_border:
                command += ["--border", str(png_border if fmt == "png" else 16)]
            if fmt == "svg":
                command += ["--svg-theme", "light", "--embed-svg-fonts", "false"]
            command += ["--output", str(output_dir), str(source_dir)]
            if os.name == "nt" and fmt == "png":
                # Keep capturePage bounds and pixels consistent on mixed-DPI displays.
                # Unknown Chromium switches must follow the input for Draw.io's parser.
                command.append("--force-device-scale-factor=1")
            print(f"Exporting {len(paths)} {fmt.upper()} files...", flush=True)
            result = subprocess.run(command, capture_output=True, text=True, encoding="utf-8", errors="replace",
                                    timeout=max(120, 15 * len(paths)),
                                    creationflags=subprocess.CREATE_NO_WINDOW if os.name == "nt" else 0)
            if result.returncode:
                raise RuntimeError(result.stdout + result.stderr)
            for name in names:
                if fmt == "svg":
                    preserve_svg_background(output_dir / (name + ".svg"), names[name])
                check_image(output_dir / (name + "." + fmt), fmt)
                if validate_output:
                    validate_output(names[name], output_dir / (name + "." + fmt), fmt)
        # Do not replace any asset until every output has passed validation.
        for name, path in names.items():
            for fmt in ("svg", "png"):
                path.with_suffix("." + fmt).write_bytes((stage / fmt / (name + "." + fmt)).read_bytes())
        print(f"Validated and replaced {len(paths) * 2} images.", flush=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--exe", default="drawio")
    parser.add_argument("--png-scale", type=float, default=3)
    parser.add_argument("--language", choices=("en", "es", "pt"))
    parser.add_argument("--sample", help="Export a scenario or legacy sample slug")
    parser.add_argument("--family", choices=FAMILIES)
    parser.add_argument("--theme", choices=THEMES)
    args = parser.parse_args()
    if args.png_scale < 3:
        parser.error("--png-scale must be at least 3 for readable high-density previews")
    paths = sample_paths(args.language, args.sample, args.family, args.theme)
    if not paths:
        parser.error("No matching native samples")
    export(args.exe, paths, args.png_scale)


if __name__ == "__main__":
    main()
