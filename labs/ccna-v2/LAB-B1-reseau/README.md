# CCNA B1 · L'agence n'ouvre plus le site du fournisseur

| Formation | Bloc | Plateforme | Durée |
|---|---|---|---|
| Formation CCNA v2.0 · leçon B1 « Qu'est-ce qu'un réseau ? » | B · Les bases du réseau (hors programme de l'examen) | Cisco Packet Tracer | 10 min |

Le lab de la vidéo **B1**. Aucune commande à taper : on observe, on raisonne (ce qui marche, ce qui ne marche pas), on regarde les voyants et on rebranche.

!!! danger "Le ticket"
    Ce matin, à l'agence, aucun poste n'ouvre le site de commandes du fournisseur. Pourtant, l'imprimante marche.

**[Télécharger le fichier Packet Tracer (.pkt)](topology/CCNA-LAB-B1.pkt)**

Ce fichier contient **la panne**. Il a été enregistré avec Packet Tracer 9.0.1 : une version plus ancienne peut refuser de l'ouvrir.

## Topologie

```
 PC-1 ──────────┐
 PC-2 ──────────┤
 IMPRIMANTE ────┼─ SW1 ── Gi0/1 ─────── ? ── [R1] ── SITE-FOURNISSEUR
 AP1 ~~~ PORTABLE (Wi-Fi)                           203.0.113.10
   L'AGENCE · 192.168.1.0/24 · passerelle R1 192.168.1.1
```

| Appareil | Adresse |
|---|---|
| PC-1, PC-2 | 192.168.1.11 et 192.168.1.12 |
| PORTABLE (Wi-Fi, par AP1) | 192.168.1.13 |
| IMPRIMANTE | 192.168.1.20 |
| R1 (passerelle de l'agence) | 192.168.1.1 |
| SITE-FOURNISSEUR (Internet simulé) | 203.0.113.10 |

## Ta mission

1. Vérifie le symptôme : sur PC-1, ouvre le navigateur (Desktop → Web Browser) et demande http://203.0.113.10
2. Cherche ce qui marche : depuis PC-1, envoie un ping à l'imprimante, à PC-2 et au portable en Wi-Fi
3. Cherche ce qui ne marche pas : depuis PC-1, envoie un ping à la passerelle, le routeur R1
4. Regarde les voyants des câbles et les ports où ils arrivent : lequel est en cause ?
5. Corrige, sans taper aucune commande
6. Valide : la passerelle répond et la page du site s'ouvre

## Vérifie avec

```
ping 192.168.1.20   ·   ping 192.168.1.12   ·   ping 192.168.1.13   ·   ping 192.168.1.1
http://203.0.113.10   (navigateur de PC-1)
```

## Solution

??? success "Afficher la solution"
    **Cause.** Le câble venu de SW1 (GigabitEthernet0/1) arrive sur le port GigabitEthernet0/2 de R1, un port jamais configuré, donc éteint (voyants rouges), au lieu de GigabitEthernet0/0, la passerelle de l'agence.

    **Correction.** Rebrancher le câble sur GigabitEthernet0/0. Le voyant côté switch passe à l'orange une trentaine de secondes, puis au vert.

    **Bonne pratique.** Étiqueter chaque câble aux deux bouts (appareil et port).
