"""Rebuild language galleries from the canonical catalog and sample captions."""
from sample_catalog import ROOT, LANGUAGES, FAMILIES, catalog


def gallery(language):
    base = ROOT / "samples" / language
    lines = ["# Sample gallery", "",
             "Browse by family, scenario and theme. Open Draw.io or XML to edit; "
             "open SVG for a scalable preview or PNG for a high-density image.", "",
             "[Core](#core) · [C4](#c4) · [Connectors](#connectors) · [Optional modules](#optional-modules)", ""]
    for family in FAMILIES:
        lines += [f"## {family.upper() if family == 'c4' else family.title()}", ""]
        items = [item for item in catalog() if item["family"] == family]
        for scenario in dict.fromkeys(item["scenario"] for item in items):
            lines += [f"### {scenario}", ""]
            for item in sorted((i for i in items if i["scenario"] == scenario),
                               key=lambda i: i["theme"] != "light"):
                prefix = item["path"].removesuffix(".drawio")
                caption = (base / item["path"]).with_name("README.md").read_text(encoding="utf-8").splitlines()[0].removeprefix("# ")
                lines += [f"#### {item['theme'].title()}", "", f"[![{caption}]({prefix}.svg)]({prefix}.svg)", "",
                          " · ".join(f"[{label}]({prefix}.{extension})" for label, extension in
                                     (("Draw.io", "drawio"), ("XML", "xml"), ("SVG", "svg"), ("PNG", "png"))), ""]
    lines += ["## Optional modules", "", "These modules keep their examples with their independent libraries and packages.", ""]
    for module in ("UML2", "BPMN", "Security"):
        lines += [f"- [{module} examples](../../src/Matios.Architecture.Kit.{module}/samples/{language}/README.md)"]
    return "\n".join(lines) + "\n"


def main():
    for language in LANGUAGES:
        (ROOT / "samples" / language / "README.md").write_text(gallery(language), encoding="utf-8")


if __name__ == "__main__":
    main()
