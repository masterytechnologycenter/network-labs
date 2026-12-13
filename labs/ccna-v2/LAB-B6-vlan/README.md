# LAB B6 · Le nouveau poste de la compta ne joint personne

| Bloc | Packet Tracer | EVE-NG / PnetLab | Durée |
|---|---|---|---|
| B · Les bases du réseau (hors programme de l'examen) | ✓ complet | ✗ (lab Packet Tracer seulement) | 10 min |

!!! danger "Le ticket"
    Le nouveau poste de la compta, installé ce matin dans le bureau d'à côté, ne joint aucun autre poste de la compta.

## Ta mission

1. Vérifie le symptôme : COMPTA-3 envoie un ping à COMPTA-1, puis COMPTA-1 en envoie un à COMPTA-2
2. En mode Simulation, regarde jusqu'où va la diffusion ARP
3. Sur SW1, trouve dans quel VLAN se trouve chaque port
4. Corrige le port du nouveau poste
5. Valide : COMPTA-3 joint COMPTA-1, mais RH-1 ne le joint toujours pas. Explique pourquoi
6. Bonus (bonne pratique) : range les ports inutilisés dans un VLAN parking, et éteins-les

## Vérifie avec

```
ping 192.168.10.11   ·   ping 192.168.10.12
show vlan brief   (SW1)
```

## Démarrer le lab

Ouvre le fichier `topology/CCNA-LAB-B6.pkt`. Il a été enregistré avec Packet Tracer 9.0.1 : une version plus ancienne peut refuser de l'ouvrir.

## Solution (formateur)

Le port Fa0/3 n'avait jamais été configuré : il était resté dans le VLAN 1, celui par défaut.
Correction : `interface FastEthernet0/3`, puis `switchport mode access` et `switchport access vlan 10`.
Bonne pratique : `vlan 999` et `name PARKING`, puis sur les ports inutilisés `switchport access vlan 999` et `shutdown`.
