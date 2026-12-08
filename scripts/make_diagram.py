#!/usr/bin/env python3
"""Dessine le schéma d'un lab (style PnetLab) à partir de la section `eve` de son inventory.yml.

Usage (depuis la racine de mtc-video) :
    python scripts/make_diagram.py labs/debutants/DEB-01-switch-vs-routeur          écrit diagrams/topology.svg
    python scripts/make_diagram.py labs/debutants/DEB-01-switch-vs-routeur --png    + diagrams/topology.png (1800 px, via Edge sans fenêtre)

Lit : nœuds (icône, position), liens [A, iface, B, iface], zones, textes (comme make_unl.py),
et les adresses `ip` des nœuds de la section `nodes`. Les icônes de public/icons sont intégrées au SVG.
Dépendance : PyYAML.
"""
import base64, shutil, subprocess, sys
from pathlib import Path
from xml.sax.saxutils import escape

import yaml

sys.path.insert(0, str(Path(__file__).resolve().parent))
import habillage  # noqa: E402  (habillage commun avec make_unl.py)
import lab_inventory  # noqa: E402

ICONS = Path("public/icons")
W_PNG = 1800
NODE_W, NODE_H = 96, 64


def icon_uri(name):
    p = ICONS / name
    mime = "image/svg+xml" if p.suffix == ".svg" else "image/png"
    return f"data:{mime};base64,{base64.b64encode(p.read_bytes()).decode()}"


def pill(x, y, text, col="#1F6FB2"):
    w = max(52, len(text) * 9.5 + 22)
    return (f'<rect x="{x - w / 2:.1f}" y="{y - 13}" width="{w:.1f}" height="26" rx="13" fill="#fff" stroke="{col}" stroke-width="2.5"/>'
            f'<text x="{x:.1f}" y="{y + 6}" text-anchor="middle" class="mono b" font-size="15" fill="#0D2B55">{escape(text)}</text>')


def textbox(t, deco=False):
    lines = str(t["text"]).split("\n")
    size = t.get("size", 15)
    cls = "mono" if t.get("mono", True) else "sans"
    cls += " b" if t.get("bold") else ""
    col = t.get("color", "#1B2433")
    w = max(len(l) for l in lines) * size * (0.6 if "mono" in cls else 0.55) + 24
    h = len(lines) * size * 1.45 + 14
    out = ""
    if t.get("box", True):
        if deco:  # encadré à liseré bleu de l'habillage MTC
            out += (f'<rect x="{t["x"]}" y="{t["y"] + 2}" width="{w:.0f}" height="{h:.0f}" rx="8" fill="#061433" fill-opacity="0.08"/>'
                    f'<rect x="{t["x"]}" y="{t["y"]}" width="{w:.0f}" height="{h:.0f}" rx="8" fill="#fff" stroke="#D7DEE8" stroke-width="1.5"/>'
                    f'<rect x="{t["x"]}" y="{t["y"]}" width="5" height="{h:.0f}" rx="2" fill="{habillage.BLUE}"/>')
        else:
            out += f'<rect x="{t["x"]}" y="{t["y"]}" width="{w:.0f}" height="{h:.0f}" rx="6" fill="#fff" stroke="{t.get("border", "#AEB8C6")}" stroke-width="1.5"/>'
    for i, l in enumerate(lines):
        out += f'<text x="{t["x"] + 12}" y="{t["y"] + 7 + size * (1.1 + 1.45 * i):.1f}" class="{cls}" font-size="{size}" fill="{col}">{escape(l)}</text>'
    return out


def main():
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    lab = Path(sys.argv[1])
    inv = lab_inventory.load(lab)  # labs par étapes et labs de pannes
    meta = inv["lab"]
    eve, deco = habillage.preparer(inv)
    pos = {n: tuple(v["position"]) for n, v in eve["nodes"].items()}
    # Nuages PNETLab (réseau de gestion) : dessinés comme un nœud « Cloud » relié par un lien
    for c in eve.get("clouds", []):
        pos[c["name"]] = tuple(c["position"])
        eve.setdefault("links", [])
        eve["links"] = list(eve["links"]) + [[c["node"], c["iface"], c["name"], c.get("type", "pnet0")]]
        eve["nodes"] = {**eve["nodes"], c["name"]: {"icon": "Cloud.png", "position": c["position"]}}
    ips = {n["name"]: n.get("ip") for n in inv.get("nodes", []) if isinstance(n, dict)}
    # pas de doublon : une adresse déjà écrite dans un texte de l'habillage n'est pas répétée sous le nœud (09/11/2026)
    deja = " ".join(str(t["text"]) for t in eve.get("texts", []))
    ips = {k: v for k, v in ips.items() if v and str(v).split()[-1] not in deja}

    xs = [p[0] for p in pos.values()] + [z["x"] for z in eve.get("zones", [])] + [z["x"] + z["w"] for z in eve.get("zones", [])]
    ys = [p[1] for p in pos.values()] + [z["y"] for z in eve.get("zones", [])] + [z["y"] + z["h"] for z in eve.get("zones", [])]
    ys += [t["y"] for t in eve.get("texts", [])]
    xs += [t["x"] for t in eve.get("texts", [])]  # les titres ne doivent pas être coupés à gauche
    # … ni les encadrés à droite : largeur estimée du texte (police mono ≈ 0,6 × taille par caractère)
    xs += [t["x"] + max(len(l) for l in str(t["text"]).split(chr(10))) * t.get("size", 15) * 0.6 + 24 - 130
           for t in eve.get("texts", []) if t.get("box", True)]
    if deco:
        b, tk = deco["bandeau"], deco["ticket"]
        xs += [b["x"] - 20, b["x"] + b["w"] - 110]
        ys += [b["y"]]
        if tk:
            ys += [tk["y"] + 40 + len(tk["lignes"]) * 21]
    x0, x1 = min(xs) - 110, max(xs) + 130
    y0, y1 = min(ys) - 70, max(ys) + 60
    W, H = x1 - x0, y1 - y0 + 44
    title = f'PnetLab · {eve["name"]}.unl · topology'

    s = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W_PNG}" height="{W_PNG * H / W:.0f}" viewBox="{x0} {y0 - 44} {W} {H}">',
         '<style>.mono{font-family:"JetBrains Mono",Consolas,monospace}.sans{font-family:Inter,"Segoe UI",Arial,sans-serif}.b{font-weight:700}</style>',
         '<defs><pattern id="g" width="24" height="24" patternUnits="userSpaceOnUse"><path d="M24 0H0V24" fill="none" stroke="#DDE3EC" stroke-width="1"/></pattern></defs>',
         f'<rect x="{x0}" y="{y0 - 44}" width="{W}" height="{H}" fill="#fff"/><rect x="{x0}" y="{y0}" width="{W}" height="{H - 44}" fill="url(#g)"/>',
         f'<rect x="{x0}" y="{y0 - 44}" width="{W}" height="44" fill="#1B2230"/>',
         f'<text x="{x0 + 16}" y="{y0 - 15}" class="mono" font-size="19" fill="#fff">{escape(title)}</text>']
    for z in eve.get("zones", []):
        col = z.get("color", "#0B37D4")
        s.append(f'<rect x="{z["x"]}" y="{z["y"]}" width="{z["w"]}" height="{z["h"]}" rx="{14 if deco else 0}" fill="{col}" fill-opacity="{z.get("opacity", 0.09)}" stroke="{col}" stroke-width="3" stroke-dasharray="10 6"/>')
        if deco:  # titre de zone en pastille
            pw = len(z["label"]) * 8.4 + 26
            px = z["x"] + z["w"] - 14 - pw if z.get("title_align") == "right" else z["x"] + 14
            s.append(f'<rect x="{px:.0f}" y="{z["y"] - 13}" width="{pw:.0f}" height="26" rx="13" fill="{col}"/>'
                     f'<text x="{px + 13:.0f}" y="{z["y"] + 5}" class="sans b" font-size="14" fill="#fff">{escape(z["label"])}</text>')
            continue
        right = z.get("title_align") == "right"  # titre à droite quand un lien entre par le coin gauche
        tx, anchor = (z["x"] + z["w"] - 12, "end") if right else (z["x"] + 12, "start")
        s.append(f'<text x="{tx}" y="{z["y"] + 26}" text-anchor="{anchor}" class="sans b" font-size="18" fill="{z.get("title_color", col)}">{escape(z["label"])}</text>')
    pills = []
    # diagram_links : schéma « documenté » distribué aux apprenants, quand il diffère volontairement du câblage réel
    all_links = inv.get("diagram_links") or eve["links"]
    # liens parallèles (ex. EtherChannel) : décalés de part et d'autre de l'axe, sinon ils se superposent
    pair_n = {}
    for l in all_links:
        pair_n[frozenset((l[0], l[2]))] = pair_n.get(frozenset((l[0], l[2])), 0) + 1
    pair_k = {}
    for a, ai, b, bi in all_links:
        (ax, ay), (bx, by) = pos[a], pos[b]
        key = frozenset((a, b))
        n_par, k_par = pair_n[key], pair_k.get(key, 0)
        pair_k[key] = k_par + 1
        if n_par > 1:
            ln = max(((bx - ax) ** 2 + (by - ay) ** 2) ** 0.5, 1)
            off = (k_par - (n_par - 1) / 2) * 80  # assez pour que les pastilles d'interface ne se touchent pas
            if a > b:  # même sens de décalage quel que soit l'ordre des extrémités
                off = -off
            dx, dy = -(by - ay) / ln * off, (bx - ax) / ln * off
            ax, ay, bx, by = ax + dx, ay + dy, bx + dx, by + dy
        if n_par > 1:
            # faisceau : chaque trait part du centre de l'icône, s'écarte, court parallèle sous les pastilles et revient au centre
            # de l'autre icône ; un trait décalé de bout en bout dépassait à côté des icônes (« erreur de lien » INC-05, 05/11/2026)
            (cx1, cy1), (cx2, cy2) = pos[a], pos[b]
            pts = [(cx1, cy1), (ax + (bx - ax) * 0.2, ay + (by - ay) * 0.2), (ax + (bx - ax) * 0.8, ay + (by - ay) * 0.8), (cx2, cy2)]
            s.append(f'<polyline points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in pts)}" fill="none" stroke="#2A6FB0" stroke-width="3.5" stroke-linejoin="round"/>')
        else:
            s.append(f'<line x1="{ax}" y1="{ay}" x2="{bx}" y2="{by}" stroke="#2A6FB0" stroke-width="3.5"/>')
        for f, lab_ in ((0.3, ai), (0.7, bi)):
            pills.append(pill(ax + (bx - ax) * f, ay + (by - ay) * f, lab_))
    s += pills
    for n, v in eve["nodes"].items():
        x, y = pos[n]
        s.append(f'<image href="{icon_uri(v["icon"])}" x="{x - NODE_W / 2}" y="{y - NODE_H / 2}" width="{NODE_W}" height="{NODE_H}"/>')
        s.append(f'<text x="{x}" y="{y + NODE_H / 2 + 22}" text-anchor="middle" class="sans b" font-size="18" fill="#1B2433" stroke="#fff" stroke-width="6" paint-order="stroke">■ {escape(n)}</text>')
        if ips.get(n):
            s.append(f'<text x="{x}" y="{y + NODE_H / 2 + 44}" text-anchor="middle" class="mono" font-size="16" fill="#1B2433" stroke="#fff" stroke-width="6" paint-order="stroke">{escape(ips[n])}</text>')
    for t in eve.get("texts", []):
        s.append(textbox(t, bool(deco)))
    if deco:  # bandeau et carte « Ticket »
        b = deco["bandeau"]
        kick = b["kicker"].split(" · ", 1)[1]
        s.append(f'<rect x="{b["x"]}" y="{b["y"]}" width="{b["w"]:.0f}" height="{b["h"]}" rx="14" fill="{habillage.NAVY}"/>'
                 f'<text x="{b["x"] + 24}" y="{b["y"] + 28}" class="sans b" font-size="13" letter-spacing="2">'
                 f'<tspan fill="#fff">MASTERY </tspan><tspan fill="{habillage.BLUE_L}">TECH </tspan><tspan fill="{habillage.LIME_L}">CENTER</tspan>'
                 f'<tspan fill="#AEB8C6"> · {escape(kick)}</tspan></text>'
                 f'<text x="{b["x"] + 24}" y="{b["y"] + 60}" class="sans b" font-size="25" fill="#fff">{escape(b["titre"])}</text>')
        bw = len(b["badge"]) * 7.4 + 22
        s.append(f'<rect x="{b["x"] + 24}" y="{b["y"] + 72}" width="{bw:.0f}" height="22" rx="11" fill="{habillage.LIME}"/>'
                 f'<text x="{b["x"] + 35}" y="{b["y"] + 88}" class="sans b" font-size="12.5" fill="#fff">{escape(b["badge"])}</text>')
        tk = deco["ticket"]
        if tk:
            th = 46 + len(tk["lignes"]) * 21
            s.append(f'<rect x="{tk["x"]:.0f}" y="{tk["y"] + 3}" width="{tk["w"]}" height="{th}" rx="10" fill="#061433" fill-opacity="0.10"/>'
                     f'<rect x="{tk["x"]:.0f}" y="{tk["y"]}" width="{tk["w"]}" height="{th}" rx="10" fill="#fff" stroke="#D7DEE8" stroke-width="1.5"/>'
                     f'<rect x="{tk["x"]:.0f}" y="{tk["y"]}" width="7" height="{th}" rx="3" fill="{habillage.RED}"/>'
                     f'<text x="{tk["x"] + 22:.0f}" y="{tk["y"] + 26}" class="sans b" font-size="13.5" letter-spacing="1.5" fill="{habillage.RED}">{escape(tk["label"])}</text>')
            for i, l in enumerate(tk["lignes"]):
                s.append(f'<text x="{tk["x"] + 22:.0f}" y="{tk["y"] + 50 + i * 21}" class="sans" font-size="15" fill="{habillage.INK}">{escape(l)}</text>')
    s.append("</svg>")

    out = lab / "diagrams" / "topology.svg"
    out.parent.mkdir(exist_ok=True)
    out.write_text("\n".join(s), encoding="utf-8")
    print(f"Écrit : {out}  ({meta['id']})")

    if "--png" in sys.argv:
        edge = next((p for p in [shutil.which("msedge"),
                                 r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
                                 r"C:\Program Files\Microsoft\Edge\Application\msedge.exe"] if p and Path(p).exists()), None)
        if not edge:
            sys.exit("Microsoft Edge introuvable : ouvre topology.svg et exporte-le en PNG.")
        png = (lab / "diagrams" / "topology.png").resolve()
        h = round(W_PNG * H / W)
        subprocess.run([edge, "--headless=new", "--disable-gpu", "--hide-scrollbars", f"--window-size={W_PNG},{h}",
                        f"--screenshot={png}", out.resolve().as_uri()], check=True, capture_output=True)
        print(f"Écrit : {png}")


if __name__ == "__main__":
    main()
