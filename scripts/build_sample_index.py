"""Rebuild language galleries from the canonical catalog and sample captions."""
from sample_catalog import ROOT, LANGUAGES, FAMILIES, catalog


def base_gallery(language):
    base = ROOT / "samples" / language
    lines = ["# Sample gallery", "",
             "Browse by family, scenario and theme. Open Draw.io or XML to edit; "
             "open SVG for a scalable preview or PNG for a high-density image.", "",
             "[Core](#core) · [C4](#c4) · [Connectors](#connectors) · [All groups](../README.md)", ""]
    for family in FAMILIES:
        lines += [f"## {family.upper() if family == 'c4' else family.title()}", ""]
        items = [item for item in catalog() if item["family"] == family]
        for scenario in dict.fromkeys(item["scenario"] for item in items):
            lines += [f"### {scenario}", ""]
            for item in sorted((i for i in items if i["scenario"] == scenario),
                               key=lambda i: i["theme"] != "light"):
                prefix = item["path"].removeprefix("base/").removesuffix(".drawio")
                caption = (base / item["path"]).with_name("README.md").read_text(encoding="utf-8").splitlines()[0].removeprefix("# ")
                lines += [f"#### {item['theme'].title()}", "", f"[![{caption}]({prefix}.svg)]({prefix}.svg)", "",
                          " · ".join(f"[{label}]({prefix}.{extension})" for label, extension in
                                     (("Draw.io", "drawio"), ("XML", "xml"), ("SVG", "svg"), ("PNG", "png"))), ""]
    return "\n".join(lines).rstrip() + "\n"


def gallery(language):
    lines = [f"# MATIOS samples · {language.upper()}", "",
             "All thirteen groups are available as real folders in this directory.", "",
             "| Group | Examples | Contents |", "| --- | --- | --- |",
             "| [Base](base/README.md) | 22 | Core, C4 and connectors |",
             "| [UML2](uml2/README.md) | 32 | UML structure and behavior |",
             "| [BPMN](bpmn/README.md) | 32 | Processes, collaboration, choreography and conversation |",
             "| [Security](security/README.md) | 32 | Threats, identity, Zero Trust and operations |",
             "| [Cloud](cloud/README.md) | 32 | Foundations, compute, data and hybrid resilience |",
             "| [AI](ai/README.md) | 32 | Inference, retrieval, agents/tools and assurance |",
             "| [Data](data/README.md) | 32 | Modeling, movement, platforms and governance |",
             "| [DevOps](devops/README.md) | 32 | Source, builds, delivery and operations |",
             "| [Integration](integration/README.md) | 32 | Connectivity, routing, messaging and reliability |",
             "| [Observability](observability/README.md) | 32 | Instrumentation, pipelines, objectives and response |",
             "| [Icons](icons/README.md) | 14 | Independent technology marks, concepts and file formats |",
             "| [Blocks](blocks/README.md) | 16 | Reusable profiles, workspaces and review structures |",
             "| [Network](network/README.md) | 20 | Topology, numbered ports, rack elevations and editable links |", "",
             "360 editable examples per language. Each example includes DRAWIO, XML, SVG and PNG.", "",
             "Open a group to browse its scenarios and light/dark themes."]
    return "\n".join(lines).rstrip() + "\n"


def main():
    for language in LANGUAGES:
        base = ROOT / "samples" / language
        (base / "README.md").write_text(gallery(language), encoding="utf-8")
        (base / "base/README.md").write_text(base_gallery(language), encoding="utf-8")


if __name__ == "__main__":
    main()
