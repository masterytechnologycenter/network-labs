# LAB 2.4 · Le site B ne joint plus le serveur du site A

| Objectif CCNA v2 | Packet Tracer | PNETLab | Durée |
|---|---|---|---|
| 2.4 | fichier `.pkt` bientôt disponible | ✓ complet (routeurs vIOS, switchs vIOS L2, capture Wireshark sur les liens) | 8 min |

![Topologie](diagrams/topology.png)

!!! danger "Le ticket"
    Les utilisateurs du site B ne joignent plus le serveur de fichiers du site A. Le site A fonctionne. Deux interventions ont eu lieu hier.

## Ta mission

1. Lis `show logging` sur chaque équipement : un câble est-il tombé, un port s’est-il éteint ?
2. Teste par étapes, avec un ping étendu et une source précise
3. Localise le saut où tout s’arrête avec traceroute
4. Trouve et corrige les 2 pannes : une de niveau 2, une de niveau 3
5. Valide de bout en bout depuis PC-B, capture le trafic, puis sauvegarde

## Vérifie avec

```
show logging | include changed
show vlan brief
show interfaces gigabitEthernet 1/0 switchport
show ip route
ping 10.1.1.50 source 10.2.20.1
traceroute 10.1.1.50
```

## Démarrer le lab

- **PNETLab** : importe `topology/CCNA-LAB-2-4-Multi-pannes.unl`. Les configurations de départ (avec la panne) se chargent au démarrage. Il faut tes propres images Cisco vIOS et vIOS L2.
- **Packet Tracer** : le fichier `.pkt` de ce lab arrive bientôt. En attendant, fais-le dans PNETLab.
- Deux lignes ne sont pas la panne, n’y touche pas : l’adresse 192.0.2.1 sur GigabitEthernet0/0 de R2 (elle garde le port allumé) et `vtp mode transparent` sur SW-B (elle permet au switch de créer ses VLAN au démarrage).
- Configurations : `configs/initial/` (départ, avec la panne) et `configs/final/` (corrigées).

## Solution

??? success "Afficher la solution"
    **Cause.** Niveau 2 : le port Gi1/0 de SW-B, celui de PC-B, est dans le VLAN 1 au lieu du VLAN 20. Niveau 3 : la route de R1 vers 10.2.20.0/24 a été supprimée.

    ```
    SW-B(config)# interface gigabitEthernet 1/0
    SW-B(config-if)# switchport access vlan 20
    R1(config)# ip route 10.2.20.0 255.255.255.0 10.0.12.2
    SW-B, R1# copy running-config startup-config
    ```

    **À retenir.** Le ping depuis R2 sans source réussit (la route aller est présente), mais il échoue avec la source 10.2.20.1 : c’est la route de retour qui manque.
