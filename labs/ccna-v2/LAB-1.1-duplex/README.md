# LAB 1.1 · Le poste du 2e étage rame, puis plus rien

| Objectif CCNA v2 | Packet Tracer | EVE-NG / PnetLab | Durée |
|---|---|---|---|
| 1.1 | ≈ partiel (un côté négocié « a-full », l’autre forcé « full » ; ni chute en half ni compteurs CRC) | ≈ partiel (vIOS L2 : seul le réglage forcé se voit, aucune erreur ni perte) | 6 min |

![Topologie](diagrams/topology.png)

!!! danger "Le ticket"
    Un technicien a « optimisé » les ports hier soir. Sur du vrai matériel, PC1 mettrait 20 secondes à ouvrir les fichiers du serveur. Trouve ce qu'il a forcé, et remets le lien en ordre.

!!! info "En virtuel, ce que tu verras vraiment"
    Sur EVE-NG et PnetLab (vIOS L2), les liens sont virtuels : il n'y a pas de vraie négociation. Le ping passe sans perte, et les compteurs CRC et collisions restent à 0. Le seul indice est le réglage : `full 100` d'un côté, `a-full auto` de l'autre. C'est exactement ce qu'il faut savoir repérer avant que la panne ne casse le vrai réseau.

## Ta mission

1. Repère le lien en défaut avec `show interfaces status` sur SW1 et SW2
2. Compare vitesse et duplex des deux côtés de SW1–SW2 : lequel est forcé (`full 100`), lequel est en auto (`a-full auto`) ?
3. Remets le côté forcé en auto
4. Remets les compteurs à zéro sur SW1
5. Valide : `a-full auto` des deux côtés, ping sans perte

## Vérifie avec

```
show interfaces status
show interfaces g0/1 | include Duplex|CRC|collision
show running-config interface g0/1
clear counters g0/1
```

Sur vIOS, la ligne s'écrit « Full Duplex » : le filtre `include` tient compte des majuscules.

## Démarrer le lab

- **PnetLab / EVE-NG** : importe `topology/CCNA-LAB-1-1-Duplex.unl`. Les configurations de départ (avec la panne) se chargent au démarrage.
- **Packet Tracer** : ouvre `topology/CCNA-LAB-1.1.pkt` (enregistré avec Packet Tracer 9.0.1 : une version plus ancienne peut refuser de l'ouvrir).
- Configurations : `configs/initial/` (départ, avec la panne) et `configs/final/` (corrigées, version vIOS).

## Solution

??? success "Afficher la solution"
    **Cause.** Le technicien a forcé SW2 G0/1 en 100 Mb/s full duplex. SW1 est resté en auto. Sur du vrai matériel, SW1 ne reçoit plus de négociation : il détecte la vitesse mais retombe en half duplex (Packet Tracer, lui, le laisse en « a-full »). Les deux côtés n'ont plus le même duplex : d'après Cisco, collisions tardives et erreurs CRC côté half, runts côté full, et un poste qui rame.

    **Sur EVE-NG / PnetLab (vIOS L2).** `speed auto` et `duplex auto` sont refusés (« Autoneg enabled. Speed cannot be set ») : la configuration contient aussi `negotiation auto`, qui bloque tout changement de vitesse et de duplex. On le coupe, on retire les réglages forcés, puis on le remet :

    ```
    SW2(config)# interface g0/1
    SW2(config-if)# no negotiation auto
    SW2(config-if)# no speed
    SW2(config-if)# no duplex
    SW2(config-if)# negotiation auto
    SW1# clear counters g0/1
    ```

    Résultat vérifié : `show running-config interface g0/1` ne montre plus que la description et `negotiation auto`, et `show interfaces status` affiche `a-full auto` des deux côtés.

    **Sur Packet Tracer ou un vrai Catalyst.**

    ```
    SW2(config)# interface g0/1
    SW2(config-if)# speed auto
    SW2(config-if)# duplex auto
    SW1# clear counters g0/1
    ```

    **Piège.** `negotiation auto` est une particularité de l'image vIOS L2 : ce n'est pas la commande à retenir pour le CCNA.

    **À retenir.** Règle d’or : les deux côtés en auto, ou les deux forcés à l’identique. Forcer un seul côté provoque exactement cette panne. Après correction sur du vrai matériel, CRC et collisions tardives arrêtent de monter.
