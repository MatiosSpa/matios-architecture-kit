"""Combine the base and optional configurations into fourteen independent palettes."""
import argparse
import copy
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
MODULES = ("UML2", "BPMN", "Security", "Cloud", "AI", "Data", "DevOps", "Integration", "Observability", "Icons", "Blocks", "Network")
OUTPUT = ROOT / "MATIOS_All_Modules_Configuration.json"


def compose(root=ROOT):
    config = json.loads((root / "MATIOS_DrawIO_Configuration.json").read_text(encoding="utf-8"))
    entries = config["libraries"][0]["entries"]
    ids = {entry["id"] for entry in entries}
    defaults = config["defaultLibraries"].split(";")
    for module in MODULES:
        path = root / f"src/Matios.Architecture.Kit.{module}/MATIOS_{module}_Configuration.json"
        optional = json.loads(path.read_text(encoding="utf-8"))
        for section in optional["libraries"]:
            for entry in section["entries"]:
                if entry["id"] in ids:
                    raise ValueError(f"Duplicate palette identifier: {entry['id']}")
                ids.add(entry["id"])
                entries.append(copy.deepcopy(entry))
        defaults.extend(optional["defaultLibraries"].split(";"))
    config["defaultLibraries"] = ";".join(dict.fromkeys(defaults))
    return config


def render(root=ROOT):
    return json.dumps(compose(root), ensure_ascii=False, indent=2) + "\n"


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=OUTPUT)
    args = parser.parse_args()
    args.output.write_text(render(), encoding="utf-8", newline="\n")
    print(f"Generated fourteen MATIOS palettes: {args.output}")
