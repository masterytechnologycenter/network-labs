# LAB 2.1 · L’EtherChannel ne monte pas, le VLAN 20 est coupé

| Objectif CCNA v2 | Packet Tracer | EVE-NG / PnetLab | Durée |
|---|---|---|---|
| 2.1 | fichier `.pkt` bientôt disponible | ✓ complet (switchs vIOS L2) | 7 min |

![Topologie](diagrams/topology.png)

!!! danger "Le ticket"
    Après la maintenance, plus rien ne passe entre les deux switchs : la compta (VLAN 20) et les données (VLAN 10) ne joignent plus leurs serveurs, branchés sur SW2.

## Ta mission

1. Vérifie l’état du port-channel des deux côtés
2. Compare les modes LACP de chaque port
3. Contrôle les VLAN autorisés et le VLAN natif du trunk
4. Corrige sans couper les autres VLAN
5. Valide : Po1(SU), ports en (P), ping dans le VLAN 10 (PC10 → SRV10) et dans le VLAN 20 (PC20 → SRV)

## Vérifie avec

```
show etherchannel summary
show interfaces trunk
show vlan brief
```

## Démarrer le lab

- **PnetLab / EVE-NG** : importe `topology/CCNA-LAB-2-1-EtherChannel.unl`. Les configurations de départ (avec la panne) se chargent au démarrage.
  Sur PnetLab et EVE-NG, les switchs SW1 et SW2 ont aussi la ligne `vtp mode transparent` : sans elle, le switch vIOS L2 ne crée pas au démarrage les VLAN de sa configuration. Ce n’est pas la panne, n’y touche pas.
- **Packet Tracer** : le fichier `.pkt` de ce lab arrive très bientôt. En attendant, fais-le dans EVE-NG ou PnetLab.
- Configurations : `configs/initial/` (départ, avec la panne) et `configs/final/` (corrigées).

## Solution

??? success "Afficher la solution"
    **Cause.** Panne 1 : les ports sont en LACP passive des deux côtés : personne ne lance la négociation, l’EtherChannel ne se forme pas et les ports sont suspendus, donc plus rien ne passe. Panne 2 : le VLAN 20 manque dans la liste allowed du trunk.

    ```
    SW1(config)# interface range g0/1 - 2
    SW1(config-if-range)# channel-group 1 mode active
    SW1(config)# interface port-channel 1
    SW1(config-if)# switchport trunk allowed vlan add 20
    ```

    **À retenir.** Utilise « allowed vlan add » : sans « add », tu remplaces la liste et tu coupes les autres VLAN.
