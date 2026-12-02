# PT-TP05 · L'imprimante ne marche plus pour personne

| Parcours | Niveau | Objectif CCNA v2 | Plateforme | Durée |
|---|---|---|---|---|
| TP Packet Tracer | Débutant | 1.6 Dépanner les paramètres IP d'un poste client | Cisco Packet Tracer | 10 à 15 min |

Le TP de la vidéo **Ton premier jour d'admin · ticket #4**. On reprend le réseau de [PT-TP04](../PT-TP04-dns-intranet/README.md), réparé, et on y ajoute l'imprimante de l'accueil, **Printer0**, en adresse fixe `192.168.10.50`.

> **TICKET #4** · Depuis ce matin, l'imprimante de l'accueil ne marche plus pour personne. Hier soir, tout allait bien. À toi de jouer.

**[Télécharger le fichier Packet Tracer (.pkt)](topology/PT-TP05-panne.pkt)**

Ce fichier contient **la panne** : tu peux la résoudre toi-même. Il a été enregistré avec Packet Tracer 9.0.1 : une version plus ancienne peut refuser de l'ouvrir. Dans ce cas, construis le réseau toi-même avec les tableaux ci-dessous.

## Topologie

![Topologie PT-TP05](diagrams/topology.png)

```
 PC0 ───────┐                                       ┌─ Server0 (DHCP, DNS, site intranet)
 PC1 ───────┤
 Stagiaire ─┼─ Switch0 ─ Gi0/0 [Router0] Gi0/1 ─ Switch1
 Printer0 ──┘ (Fa0/5)
        ACCUEIL 192.168.10.0/24      SERVEURS 192.168.20.0/24
```

| Appareil | Modèle Packet Tracer | Port | Adresse | Passerelle |
|---|---|---|---|---|
| Router0 | 2911 | Gi0/0 (vers Switch0 Gi0/1) | 192.168.10.1/24, `ip helper-address 192.168.20.10` | — |
| Router0 | 2911 | Gi0/1 (vers Switch1 Gi0/1) | 192.168.20.1/24 | — |
| PC0 | PC-PT | Fa0 → Switch0 Fa0/1 | DHCP | donnée par le DHCP |
| PC1 | PC-PT | Fa0 → Switch0 Fa0/2 | **tel que dans le fichier** | — |
| Stagiaire | PC-PT | Fa0 → Switch0 Fa0/4 | DHCP | donnée par le DHCP |
| **Printer0** | Printer-PT | Fa0 → Switch0 **Fa0/5** | **192.168.10.50/24 (fixe)** | 192.168.10.1 |
| Server0 | Server-PT | Fa0 → Switch1 Fa0/1 | 192.168.20.10/24 | 192.168.20.1 |

**Server0 → Services :** DHCP (pool `BUREAU`, passerelle `192.168.10.1`, DNS `192.168.20.10`, de `192.168.10.100` à `192.168.10.149`) et DNS (`intranet.mastery.lab` → `192.168.20.10`), comme à la fin de PT-TP04.

## Ta mission

1. **Ouvre le `.pkt`.** **PC0** → Desktop → **Command Prompt** : `ping 192.168.10.50`. L'imprimante répond-elle ?
2. Toujours sur PC0 : `arp -a`. Note l'**adresse physique** (MAC) associée à 192.168.10.50.
3. **Printer0** → Config → **FastEthernet0** : quelle est sa MAC Address ? Est-ce la même ? **Qui répond à la place de l'imprimante ?**

??? tip "Indice"
    Deux appareils ne peuvent pas avoir la même adresse IP sur un réseau. Regarde l'IP Configuration de chaque PC de l'accueil : l'un d'eux n'est pas en DHCP…

## Solution

??? success "Afficher la solution"
    **Ce qu'on voit :**
    - `ping 192.168.10.50` : 4 réponses sur 4 ;
    - `arp -a` : `192.168.10.50   00e0.f908.3baa   dynamic` ;
    - Printer0 → Config → FastEthernet0 : MAC Address **000B.BE5E.DB69**. Ce n'est donc pas l'imprimante qui répond.

    **La cause :** **PC1** a reçu une adresse fixe, `192.168.10.50`, la même que l'imprimante. C'est un **conflit d'adresse IP** : ce qui était destiné à l'imprimante part vers PC1.

    Preuve que c'est bien PC1 : sa Link Local Address IPv6, `FE80::2E0:F9FF:FE08:3BAA`, est fabriquée à partir de sa MAC (00E0.F908.3BAA). Elle se termine elle aussi par **3BAA**.

    **La correction :** **PC1** → Desktop → IP Configuration → coche **DHCP**. Il reçoit `DHCP request successful.` et une adresse de la plage du serveur (en général **192.168.10.102**), loin de l'imprimante.

    **Ce que tu dois voir après la correction :** sur PC0, vide la table ARP, refais le ping, puis relis la table :
    ```
    arp -d
    ping 192.168.10.50
    arp -a
    ```
    La ligne 192.168.10.50 affiche maintenant **000b.be5e.db69** : la MAC de Printer0.

    **La règle à retenir :** une adresse fixe (imprimante, serveur) se choisit **hors de la plage DHCP** et se note dans la documentation du réseau, pour que personne ne la réutilise.

## Pour aller plus loin

Remets la panne et passe en mode **Simulation** avec le filtre **ARP** : lance le ping depuis PC0 et regarde qui envoie la réponse ARP.

**Sources :** RFC 826, *An Ethernet Address Resolution Protocol* ; RFC 4291, annexe A (*Creating Modified EUI-64 Format Interface Identifiers*).
