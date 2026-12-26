# LAB 2.3 · Le schéma réseau est faux

| Objectif CCNA v2 | Packet Tracer | PNETLab | Durée |
|---|---|---|---|
| 2.3 | fichier `.pkt` bientôt disponible | ✓ complet (routeurs vIOS, switchs vIOS L2) | 5 min |

![Topologie](diagrams/topology.png)

!!! danger "Le ticket"
    Le schéma de l’étage date de l’an dernier. Deux câbles ont été inversés depuis. Avant toute intervention, il faut un schéma exact.

## Ta mission

1. Avec CDP, liste chaque voisin et les ports des deux côtés
2. Active LLDP sur R1, SW1, SW2 et SW3 (pas sur le FAI) et compare avec CDP
3. Complète les ports du schéma et repère les 2 inversions
4. Corrige les descriptions aux deux bouts de chaque câble (SW3, SW1 et SW2)
5. Désactive CDP et LLDP sur le port vers le fournisseur, puis sauvegarde

## Vérifie avec

```
show cdp neighbors
show cdp neighbors detail
show lldp neighbors
show interfaces description
show cdp interface
```

## Démarrer le lab

- **PNETLab** : importe `topology/CCNA-LAB-2-3-CDP-LLDP.unl`. Les configurations de départ (avec la panne) se chargent au démarrage.
- **Packet Tracer** : le fichier `.pkt` de ce lab arrive bientôt. En attendant, fais-le dans PNETLab.
- Configurations : `configs/initial/` (départ, avec la panne) et `configs/final/` (corrigées).

## Solution

??? success "Afficher la solution"
    **Cause.** Sur SW3, les câbles de G0/1 et G0/2 sont inversés par rapport au schéma et aux descriptions : G0/1 va vers SW2 G0/2, G0/2 vers SW1 G0/2. Les descriptions de l’autre bout sont donc fausses elles aussi : SW1 G0/2 annonce SW3 G0/1 (en réalité G0/2), SW2 G0/2 annonce SW3 G0/2 (en réalité G0/1). LLDP n’est pas actif, et CDP parle au fournisseur.

    ```
    show cdp neighbors   (sur chaque équipement)
    R1, SW1, SW2, SW3(config)# lldp run   ! pas sur le FAI
    SW3(config)# interface g0/1
    SW3(config-if)# description Vers SW2 G0/2
    SW3(config)# interface g0/2
    SW3(config-if)# description Vers SW1 G0/2
    SW1(config)# interface g0/2
    SW1(config-if)# description Vers SW3 G0/2
    SW2(config)# interface g0/2
    SW2(config-if)# description Vers SW3 G0/1
    R1(config)# interface g0/2   ! vers le fournisseur
    R1(config-if)# no cdp enable
    R1(config-if)# no lldp transmit
    R1(config-if)# no lldp receive
    R1, SW1, SW2, SW3# copy running-config startup-config
    ```

    **À retenir.** Note toujours le port local ET le port distant : c’est la paire qui fait la documentation.
