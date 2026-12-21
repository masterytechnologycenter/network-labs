# LAB 2.2 · Le téléphone s’allume mais reste sans tonalité

| Objectif CCNA v2 | Packet Tracer | EVE-NG / PnetLab | Durée |
|---|---|---|---|
| 2.2 | ✓ complet (téléphone 7960 + routeur 2811 (CME)) | ✗ impossible (pas de téléphone IP émulé) | 5 min |

!!! danger "Le ticket"
    Le nouveau téléphone s’allume (PoE OK) mais n’obtient pas d’adresse dans le réseau voix 10.1.150.0/24. Le PC derrière fonctionne.

## Ta mission

1. Lis la configuration du port Fa0/5
2. Vérifie le VLAN voix et son étendue DHCP sur R1
3. Contrôle l’alimentation PoE et le voisin CDP
4. Corrige : VLAN voix 150 sur le port
5. Valide : le téléphone reçoit une adresse en 10.1.150.x

## Vérifie avec

```
show interfaces fa0/5 switchport
show power inline
show cdp neighbors detail
```

## Démarrer le lab

- **Packet Tracer** : ouvre [`topology/CCNA-LAB-2.2.pkt`](topology/CCNA-LAB-2.2.pkt) (enregistré avec Packet Tracer 9.0.1). Le switch 3560-24PS alimente le téléphone en PoE.
- Configurations : `configs/initial/` (départ, avec la panne) et `configs/final/` (corrigées).

## Solution

??? success "Afficher la solution"
    **Cause.** Le port Fa0/5 n’a pas de VLAN voix : le téléphone ne reçoit pas l’information VLAN 150 par CDP et reste dans le VLAN données.

    ```
    SW1(config)# interface fa0/5
    SW1(config-if)# switchport voice vlan 150
    ```

    **À retenir.** Le switch annonce le VLAN voix au téléphone par CDP ; le téléphone étiquette alors sa voix en VLAN 150.
