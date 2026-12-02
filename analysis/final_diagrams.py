"""Draw a complete frozen placement with individually labelled ports on every edge."""

from collections import defaultdict
from graphlib import TopologicalSorter
from html import escape
from pathlib import Path
from time import perf_counter
from xml.etree import ElementTree as ET

import generate_t3 as t3
from final_audit import METRICS, S1, graph, identify, match
from t2_formal_check import breakdown

SVG = "http://www.w3.org/2000/svg"
ET.register_namespace("", SVG)
INK = "#172e43"
TEAL = "#006b70"
FILL = {"Bootstrap1": "#fff0cf", "Bootstrap2": "#eee8ff", "Modswitch": "#edf1f6"}


def tag(parent, name, **attributes):
    """Append and return an SVG element, converting Python-style attribute names to SVG names."""
    return ET.SubElement(
        parent, "{" + SVG + "}" + name, {k.replace("_", "-"): str(v) for k, v in attributes.items()}
    )


def label(parent, x, y, value, size=15, **attrs):
    """Append an SVG text label at (x, y) in viewBox coordinates and return the element."""
    node = tag(parent, "text", x=x, y=y, font_size=size, **attrs)
    node.text = str(value)
    return node


def placement_svg(case_id, side, placed, source, costs):
    """Return SVG bytes for one identified frozen baseline or optimized graph.

    placed supplies nodes, edges and audited levels; source and costs identify
    the input and its exact model fees. Route edges between individually labelled
    ports. A cycle, missing edge or contradictory delivery level prevents rendering.
    """
    nodes, edges, audit = placed["nodes"], placed["edges"], placed["audit"]
    incoming, outgoing = defaultdict(list), defaultdict(list)
    edge_label = {(e["from"], e["to"]): (e["level"], e["ciphertexts"]) for e in audit["edge_levels"]}
    for i, (u, v, ct) in enumerate(edges):
        incoming[v].append(i)
        outgoing[u].append(i)
        match(edge_label[u, v], (audit["l_out"][u], ct), f"{case_id}/{side}/{u}->{v}")
    by_id = {n[0]: n for n in nodes}
    order = list(
        TopologicalSorter({n: [edges[i][0] for i in incoming[n]] for n in by_id}).static_order()
    )
    positions, ports = {}, {}
    top = 166
    for name in order:
        incident = [(i, "in") for i in incoming[name]] + [(i, "out") for i in outgoing[name]]
        height = 66 + 19 * len(incident)
        positions[name] = (top, height)
        for j, port in enumerate(incident):
            ports[port] = top + 64 + 19 * j
        top += height + 21
    lanes, routes = [], {}
    for i in sorted(range(len(edges)), key=lambda n: ports[n, "out"]):
        y1, y2 = ports[i, "out"], ports[i, "in"]
        lane = next((j for j, end in enumerate(lanes) if end < y1), len(lanes))
        if lane == len(lanes):
            lanes.append(y2)
        else:
            lanes[lane] = y2
        routes[i] = (528 + 23 * lane, y1, y2)
    width = max(820, 585 + 23 * len(lanes))
    height = top + 36
    root = ET.Element(
        "{" + SVG + "}svg",
        {
            "viewBox": f"0 0 {width} {height}",
            "width": str(width),
            "height": str(height),
            "role": "img",
            "aria-labelledby": "title desc",
            "font-family": "Arial, sans-serif",
            "fill": INK,
        },
    )
    tag(root, "title", id="title").text = f"{case_id} | {side} complete placement"
    tag(root, "desc", id="desc").text = (
        "Trace an OUT port to the arrow at the matching IN port. L is the delivered level and ct is the ciphertext count."
    )
    defs = tag(root, "defs")
    marker = tag(
        defs,
        "marker",
        id="arrow",
        viewBox="0 0 10 10",
        refX=9,
        refY=5,
        markerWidth=6,
        markerHeight=6,
        orient="auto",
    )
    tag(marker, "path", d="M 0 0 L 10 5 L 0 10 z", fill=TEAL)
    tag(root, "rect", x=0, y=0, width=width, height=height, fill="white")
    label(root, 24, 34, f"{case_id}  |  {side.capitalize()} placement", 25, font_weight="bold")
    label(
        root,
        24,
        61,
        f"Estimated inference latency {float(costs['total_ms']):,.4f} ms  |  {len(nodes)} nodes  /  {len(edges)} edges",
        17,
    )
    label(
        root,
        24,
        84,
        f"Ordinary {costs['ordinary_ms']}  ·  B1 {costs['bootstrap1_ms']}  ·  B2 {costs['bootstrap2_ms']}  ·  Modswitch {costs['modswitch_ms']}  (ms)",
        14,
    )
    label(
        root,
        24,
        106,
        f"B1 ciphertexts {audit['n_b1']}  ·  B2 pairs {audit['n_b2']}  ·  depth {audit['depth']}  ·  budget {audit['budget']}  ·  utilisation {audit['utilisation']:.6f}",
        14,
    )
    label(
        root,
        24,
        128,
        "Follow each OUT line to the arrow on its matching IN port. Crossings do not connect.",
        14,
    )
    label(
        root,
        24,
        148,
        "L = delivered level; ct = ciphertexts. Each shared operation appears and is charged once.",
        14,
    )
    for i, (u, v, ct) in enumerate(edges):
        x, y1, y2 = routes[i]
        route = tag(
            root,
            "g",
            id=f"edge-{i:03}",
            data_source=u,
            data_target=v,
            data_level=edge_label[u, v][0],
            data_ciphertexts=ct,
        )
        tag(route, "title").text = f"E{i:03}  {u} → {v}  L={edge_label[u,v][0]}  ct={ct}"
        tag(
            route,
            "path",
            d=f"M 493 {y1} H {x} V {y2} H 494",
            fill="none",
            stroke=TEAL,
            stroke_width=1.5,
            marker_end="url(#arrow)",
        )
    for name in order:
        y, h = positions[name]
        node = tag(root, "g", id="node-" + name, data_op=by_id[name][1])
        tag(
            node,
            "rect",
            x=24,
            y=y,
            width=469,
            height=h,
            rx=5,
            fill=FILL.get(by_id[name][1], "#f5faf9"),
            stroke="#79959d",
        )
        label(node, 37, y + 21, name, 16, font_weight="bold")
        label(
            node,
            37,
            y + 43,
            f"{by_id[name][1]}  |  L_in={audit['l_in'][name]}  L_out={audit['l_out'][name]}  |  {audit['node_latency_decimal_ms'][name]} ms",
            13,
        )
        for direction, indices in (("in", incoming[name]), ("out", outgoing[name])):
            for i in indices:
                u, v, ct = edges[i]
                py = ports[i, direction]
                caption = f"{direction.upper()}  E{i:03}    L={edge_label[u,v][0]}    ct={ct}"
                label(
                    node,
                    474,
                    py + 4,
                    caption,
                    13,
                    text_anchor="end",
                    fill=TEAL,
                    id=f"port-{direction}-{i:03}",
                )
                tag(node, "circle", cx=492, cy=py, r=2.2, fill=TEAL)
    label(
        root,
        24,
        height - 15,
        f"Source: {'S1 instructor baseline' if side=='baseline' else 'T2 saved optimum'}  |  input SHA-256 {source['sha256'][:20]}…",
        13,
    )
    return ET.tostring(root, encoding="utf-8", xml_declaration=True)


def verify_side(svg_path, data_path, case_id, side, expected, source):
    """Reopen one side's SVG and label JSON and check them against its frozen input.

    expected contains nodes, edges and audit; source gives the original path and
    digest. Return on success. Missing ports, reversed edges, incorrect visible
    labels, changed fees or provenance fail with the affected graph or element.
    """
    data = t3.read(data_path)
    location = f"{case_id}/{side}"
    match(data["case_id"], case_id, location + "/labels/case_id")
    match(data["side"], side, location + "/labels/side")
    for field in ("nodes", "edges", "audit"):
        match(data[field], expected[field], f"{case_id}/{side}/{field}")
    match(data["input"], source, case_id + "/" + side + "/source")
    match(
        data["costs_ms"],
        breakdown(expected["nodes"], expected["audit"]),
        case_id + "/" + side + "/costs",
    )
    root = ET.parse(svg_path).getroot()
    elements = {e.get("id"): e for e in root.iter() if e.get("id")}
    match(elements["title"].text, f"{case_id} | {side} complete placement", case_id + "/title")
    nodes, edges, audit = expected["nodes"], expected["edges"], expected["audit"]
    costs = data["costs_ms"]
    captions = [node.text for node in root.findall("{" + SVG + "}text")]
    expected_captions = (
        ("placement", f"{case_id}  |  {side.capitalize()} placement"),
        ("latency", f"Estimated inference latency {float(costs['total_ms']):,.4f} ms  |  {len(nodes)} nodes  /  {len(edges)} edges"),
        ("costs", f"Ordinary {costs['ordinary_ms']}  ·  B1 {costs['bootstrap1_ms']}  ·  B2 {costs['bootstrap2_ms']}  ·  Modswitch {costs['modswitch_ms']}  (ms)"),
        ("counts", f"B1 ciphertexts {audit['n_b1']}  ·  B2 pairs {audit['n_b2']}  ·  depth {audit['depth']}  ·  budget {audit['budget']}  ·  utilisation {audit['utilisation']:.6f}"),
    )
    for name, expected_caption in expected_captions:
        match(captions.count(expected_caption), 1, location + "/display/" + name + " / " + expected_caption)
    match(
        sorted(e[5:] for e in elements if e.startswith("node-")),
        sorted(n[0] for n in nodes),
        case_id + "/displayed nodes",
    )
    match(
        sorted(e for e in elements if e.startswith("edge-")),
        [f"edge-{i:03}" for i in range(len(edges))],
        case_id + "/displayed edges",
    )
    for name, op, *_ in nodes:
        texts = [t.text for t in elements["node-" + name].findall("{" + SVG + "}text")]
        match(
            texts[:2],
            [
                name,
                f"{op}  |  L_in={audit['l_in'][name]}  L_out={audit['l_out'][name]}  |  {audit['node_latency_decimal_ms'][name]} ms",
            ],
            case_id + "/" + name,
        )
    for i, (u, v, ct) in enumerate(edges):
        e = elements[f"edge-{i:03}"]
        level = audit["l_out"][u]
        match(
            (
                e.get("data-source"),
                e.get("data-target"),
                e.get("data-level"),
                e.get("data-ciphertexts"),
            ),
            (u, v, str(level), str(ct)),
            case_id + f"/{u}->{v}",
        )
        match(e.find("{" + SVG + "}path").get("marker-end"), "url(#arrow)", case_id + "/direction")
        for direction in ("in", "out"):
            match(
                elements[f"port-{direction}-{i:03}"].text,
                f"{direction.upper()}  E{i:03}    L={level}    ct={ct}",
                case_id + f"/{side}/{u}->{v}/{direction}",
            )


def draw_pairs(out, only=None):
    """Write the diagram index and SVG/JSON pair for every level or one selected case.

    Read each baseline from S1 and each optimum from the saved T2 placement.
    Return per-side source hashes, counts, model costs and render/check seconds.
    Unknown case IDs, existing case directories or failed output checks stop the run.
    """
    _, rows, cases, _, sources, _, _, _ = t3.load_inputs()
    receipt, html_rows = [], []
    for row, src in zip(rows, sources, strict=True):
        cid = row["case_id"]
        if only and cid != only:
            continue
        dest = out / cid
        dest.mkdir()
        links = []
        for side in ("baseline", "optimized"):
            begin = perf_counter()
            path = S1 / "cases" / (cid + ".json") if side == "baseline" else t3.ROOT / src["case"]
            case = t3.read(path) if side == "baseline" else cases[cid]
            placed = graph(case, side)
            costs = breakdown(placed["nodes"], placed["audit"])
            source = identify(path)
            stem = dest / side
            svg = stem.with_suffix(".svg")
            data = stem.with_suffix(".data.json")
            svg.write_bytes(placement_svg(cid, side, placed, source, costs))
            t3.write_json(
                data, {"case_id": cid, "side": side, "input": source, "costs_ms": costs, **placed}
            )
            verify_side(svg, data, cid, side, placed, source)
            receipt.append(
                {
                    "case_id": cid,
                    "side": side,
                    "input": source,
                    "svg": svg.relative_to(out).as_posix(),
                    "svg_sha256": t3.digest(svg),
                    "data": data.relative_to(out).as_posix(),
                    "data_sha256": t3.digest(data),
                    "nodes": len(placed["nodes"]),
                    "edges": len(placed["edges"]),
                    "metrics": {k: placed["audit"][k] for k in METRICS},
                    "costs_ms": costs,
                    "generate_and_verify_seconds": perf_counter() - begin,
                }
            )
            links.append(
                f'<td><a href="{cid}/{side}.svg">{side.capitalize()} SVG</a> · <a href="{cid}/{side}.data.json">Data</a></td>'
            )
        html_rows.append(
            f'<tr id="{cid}"><th scope="row">{escape(cid)}</th>' + "".join(links) + "</tr>"
        )
    if not receipt:
        raise ValueError("Unknown condition: " + str(only))
    (out / "index.html").write_text(
        '<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Complete placement diagrams</title>'
        "<style>body{font:16px/1.55 system-ui,sans-serif;color:#172e43;max-width:62em;margin:3em auto;padding:0 1em}table{border-collapse:collapse}th,td{text-align:left;padding:.4em 1.1em;border-bottom:1px solid #b5c9ca}a{color:#005960}</style>"
        "<main><h1>Complete placement diagrams</h1><p>Open either saved graph to trace its operators, edge levels and ciphertext counts. Zoom in to read a port. Each data file includes the input fingerprint, exact fees and complete audited graph.</p>"
        "<table><thead><tr><th>Block and input level</th><th>Instructor baseline</th><th>Saved optimum</th></tr></thead><tbody>"
        + "".join(html_rows)
        + "</tbody></table></main></html>",
        encoding="utf-8",
    )
    return receipt
