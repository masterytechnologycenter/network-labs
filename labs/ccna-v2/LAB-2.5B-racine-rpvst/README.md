# LAB 2.5 B · Depuis le remplacement de DIST1, le VLAN 20 fait un détour

| Objectif CCNA v2 | Packet Tracer | PNETLab | Durée |
|---|---|---|---|
| 2.5.a, 2.5.b (racine, rôles et états des ports) | fichier `.pkt` bientôt disponible | ✓ complet (switchs vIOS L2) | 12 min |

![Topologie](diagrams/topology.png)

!!! danger "Le ticket"
    DIST1 a été remplacé vendredi par un switch neuf (VLAN recréés à la main). Depuis, dans le VLAN 20, le trafic entre DIST1 et DIST2 passe par le switch d'accès ACC2. Et chaque fois qu'on rebranche un câble sur DIST1, le lien met une trentaine de secondes à passer le trafic.

## Ta mission (la méthode en 5 étapes)

1. **Le symptôme.** Quel VLAN est touché ? Que s'est-il passé vendredi ?
2. **Les preuves.** Pour les VLAN 10 et 20, relève sur chaque switch : qui est la racine, et pourquoi (priorité, puis adresse MAC) ; le port racine ; les ports désignés ; le port bloqué. Relève aussi le mode STP de chaque switch.
3. **La couche.** Couche 2 : c'est l'arbre STP qui décide du chemin, pas le câblage.
4. **Une correction à la fois.** D'abord le mode STP de DIST1, puis la racine : DIST1 principale et DIST2 de secours pour les deux VLAN, et plus aucune priorité sur un switch d'accès.
5. **La validation.** Refais le relevé : DIST1 est racine des VLAN 10 et 20, DIST2 a la meilleure priorité suivante, et le lien DIST1–DIST2 transporte le VLAN 20.

## Vérifie avec

```
show spanning-tree summary
show spanning-tree vlan 10
show spanning-tree vlan 20
show spanning-tree root
show running-config | include spanning-tree
```

## Démarrer le lab

- **PNETLab** : importe `topology/CCNA-LAB-2-5B-Racine-RPVST.unl`. Les configurations de départ (avec la panne) se chargent au démarrage. Il faut ta propre image Cisco vIOS L2.
- **Packet Tracer** : le fichier `.pkt` de ce lab arrive bientôt. En attendant, fais-le dans PNETLab.
- La ligne `vtp mode transparent` de DIST1, DIST2, ACC1 et ACC2 n’est pas la panne, n’y touche pas : elle permet au switch de créer ses VLAN au démarrage.
- Configurations : `configs/initial/` (départ, avec la panne) et `configs/final/` (corrigées).

## Solution

??? success "Afficher la solution"
    **Cause.** Deux pannes.

    1. **DIST1 neuf est resté dans le mode d'usine, PVST+** (`show spanning-tree summary` : `Switch is in pvst mode`). Ses ports passent par listening puis learning (15 s + 15 s) avant de transmettre : d'où les 30 secondes. Ses voisins en Rapid PVST+ reviennent eux aussi au PVST+ sur les ports qui le touchent.
    2. **Personne n'a fixé la racine sur DIST1.** DIST2 n'a une priorité de 28672 que dans le VLAN 10 : il est racine du VLAN 10. Dans le VLAN 20, ACC2 a gardé une priorité de 28672, reste d'un ancien `root secondary` : il est racine. Les ports racines de DIST1 et DIST2 pointent alors vers ACC2, et le lien DIST1–DIST2 est bloqué d'un côté dans le VLAN 20.

    ```
    DIST1(config)# spanning-tree mode rapid-pvst
    DIST1(config)# spanning-tree vlan 10,20 root primary
    DIST2(config)# no spanning-tree vlan 10 priority 28672
    DIST2(config)# spanning-tree vlan 10,20 root secondary
    ACC2(config)# no spanning-tree vlan 20 priority 28672
    ```

    **À retenir.**

    - **L'élection de la racine.** La plus petite priorité gagne ; à égalité, c'est la plus petite adresse MAC. La priorité affichée vaut la priorité configurée plus le numéro de VLAN : 24576 + 20 = 24596.
    - **Le mode par défaut d'un Catalyst neuf est PVST+.** Ajoute `spanning-tree mode rapid-pvst` à ton modèle de configuration.
    - **`root primary` est une macro.** Elle écrit `priority 24576`, ou une valeur plus basse si une racine plus prioritaire existe déjà. **`root secondary`** écrit 28672.
    - **Pas de priorité sur un switch d'accès.** La racine se place sur la distribution, avec la principale et la secondaire fixées pour **chaque** VLAN.
    - **Les rôles des ports.** Root : le meilleur chemin vers la racine. Designated : le port qui transmet sur un segment. Alternate : le port bloqué de secours (Rapid PVST+). Dans le VLAN 20 après la correction, cherche le port Alternate d'ACC1 et d'ACC2.

## Sources

- Cisco, *Catalyst 2960 Software Configuration Guide, 15.2(2)E*, chapitre « Configuring Spanning Tree Protocol » : mode par défaut PVST+, `root primary` (24576), `root secondary` (28672), identifiant système étendu, rôles Root, Designated, Alternate et Backup, interopérabilité Rapid PVST+ et PVST+. https://www.cisco.com/c/en/us/td/docs/switches/lan/catalyst2960/software/release/15-2_2_e/configuration/guide/b_1522e_2960_2960c_2960s_2960sf_2960p_cg/m_1522e_layer2_stp_2960_2960s_cg.html
