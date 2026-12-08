"""Habillage « Mastery Tech Center » des topologies de lab, commun à make_unl.py (PNETLab) et make_diagram.py (PNG).

Activé par `eve.habillage: mtc` dans inventory.yml. Ajoute :
  - un bandeau en tête (marque, titre du lab, objectif CCNA) ;
  - une carte « Ticket » à droite, avec `lab.ticket` (le symptôme, jamais la cause) ;
  - des titres de zone en pastille et des encadrés à liseré (rendus par chaque générateur).
Le contenu existant est décalé vers le bas pour laisser la place au bandeau ; rien d'autre n'est modifié.
"""
import copy
import textwrap

NAVY, BLUE, BLUE_L, LIME, LIME_L, RED, INK = "#061433", "#0B37D4", "#4D7BFF", "#53AC21", "#6CC92F", "#D93A3D", "#1B2433"
BANDEAU_H = 104
MARGE = 40
CARTE_W = 340
PARCOURS = {"ccna-v2": "CCNA v2", "debutants": "DÉBUTANTS", "incidents": "INCIDENTS EN ENTREPRISE", "securite": "SÉCURITÉ", "cas-pratiques": "CAS PRATIQUES"}


def actif(eve):
    return eve.get("habillage") == "mtc"


def _largeur_texte(t):
    size = t.get("size", 15)
    return max(len(l) for l in str(t["text"]).split("\n")) * size * 0.6 + 24


def preparer(inv):
    """Renvoie (eve décalé, éléments d'habillage) ; si l'habillage est inactif : (eve inchangé, None)."""
    eve, meta = inv["eve"], inv["lab"]
    if not actif(eve):
        return eve, None
    eve = copy.deepcopy(eve)
    # L'ancien titre texte est remplacé par le bandeau
    eve["texts"] = [t for t in eve.get("texts", [])
                    if not str(t["text"]).startswith(("CCNA v2 · LAB", "TEST ·", "CCNA v2 ·", f"{meta['id']} ·"))]
    ys = [v["position"][1] for v in eve["nodes"].values()] + [z["y"] for z in eve.get("zones", [])] + [t["y"] for t in eve["texts"]]
    dy = BANDEAU_H + 2 * MARGE - min(ys) + 10
    for v in eve["nodes"].values():
        v["position"] = [v["position"][0], v["position"][1] + dy]
    for z in eve.get("zones", []):
        z["y"] += dy
    for c in eve.get("clouds", []):
        c["position"] = [c["position"][0], c["position"][1] + dy]
    for t in eve["texts"]:
        t["y"] += dy
    xs = ([v["position"][0] + 90 for v in eve["nodes"].values()]
          + [z["x"] + z["w"] for z in eve.get("zones", [])]
          + [t["x"] + _largeur_texte(t) for t in eve["texts"] if t.get("box", True)])
    x_min = min([v["position"][0] - 60 for v in eve["nodes"].values()] + [z["x"] for z in eve.get("zones", [])]
                + [t["x"] for t in eve["texts"]] + [MARGE])
    carte_x = max(xs) + MARGE
    y0 = BANDEAU_H + 2 * MARGE
    lignes = textwrap.wrap(str(meta.get("ticket", "")).replace("`", "").replace("**", ""), 42)
    num = meta["id"].replace("CCNA-LAB-", "LAB ").replace("TEST-", "TEST · ")
    objectif = " · ".join(meta.get("ccna_v2", []))
    el = {
        "bandeau": {"x": x_min, "y": MARGE, "w": carte_x + CARTE_W - x_min, "h": BANDEAU_H,
                    "kicker": f"MASTERY TECH CENTER · {PARCOURS.get(meta.get('parcours', 'lab'), meta.get('parcours', 'lab').upper())}",
                    "titre": f"{num} · {meta['title']}",
                    "badge": f"Objectif {objectif}" if objectif else "Validation en lab"},
        "ticket": {"x": carte_x, "y": y0, "w": CARTE_W, "label": meta.get("ticket_label", "TICKET"), "lignes": lignes} if lignes else None,
    }
    return eve, el
