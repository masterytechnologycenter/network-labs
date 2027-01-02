# LAB 2.5 · Le switch du labo est devenu racine

| Objectif CCNA v2 | Packet Tracer | PNETLab | Durée |
|---|---|---|---|
| 2.5 | fichier `.pkt` bientôt disponible | ✓ complet (switchs vIOS L2) | 6 min |

![Topologie](diagrams/topology.png)

!!! danger "Le ticket"
    Depuis qu’un stagiaire a branché son switch de test, tout le trafic du VLAN 10 passe par un petit switch de bureau. Le réseau rame.

## Ta mission

1. Identifie la racine du VLAN 10 et son Bridge ID
2. Trouve le port par lequel elle est apparue
3. Protège ce port : root guard, ou BPDU guard s’il est PortFast
4. Rends DIST1 racine primaire et DIST2 secondaire
5. Valide : racine correcte, port protégé

## Vérifie avec

```
show spanning-tree vlan 10
show spanning-tree inconsistentports
show interfaces status err-disabled
```

## Démarrer le lab

- **PNETLab** : importe `topology/CCNA-LAB-2-5-Root-guard.unl`. Les configurations de départ (avec la panne) se chargent au démarrage. Il faut ta propre image Cisco vIOS L2.
- **Packet Tracer** : le fichier `.pkt` de ce lab arrive bientôt. En attendant, fais-le dans PNETLab.
- La ligne `vtp mode transparent` de DIST1, DIST2, ACC1 et LAB-SW n’est pas la panne, n’y touche pas : elle permet au switch de créer ses VLAN au démarrage.
- Configurations : `configs/initial/` (départ, avec la panne) et `configs/final/` (corrigées).

## Solution

??? success "Afficher la solution"
    **Cause.** LAB-SW a la priorité 0 et devient racine du VLAN 10 ; aucun root guard sur le port Gi1/1 d’ACC1.

    ```
    ACC1(config)# interface gigabitEthernet 1/1
    ACC1(config-if)# spanning-tree guard root
    DIST1(config)# spanning-tree vlan 10 root primary
    DIST2(config)# spanning-tree vlan 10 root secondary
    ```

    **À retenir.** L’ordre compte : root guard d’abord. Tant que l’intrus est racine avec la priorité 0, root primary ne peut pas descendre plus bas. Avec root guard, Gi1/1 passe en « root inconsistent » : visible dans show spanning-tree inconsistentports.
