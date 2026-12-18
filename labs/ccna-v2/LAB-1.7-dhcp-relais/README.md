# LAB 1.7 · Le VLAN 20 n’obtient pas d’adresse

| Objectif CCNA v2 | Packet Tracer | EVE-NG / PnetLab | Durée |
|---|---|---|---|
| 1.7 | ✓ complet | ✓ complet | 6 min |

![Topologie](diagrams/topology.png)

!!! danger "Le ticket"
    Les postes du VLAN 10 obtiennent une adresse ; ceux du VLAN 20 restent en 169.254.x.x. L’étendue du VLAN 20 existe sur le serveur.

## Ta mission

1. Confirme le symptôme sur un poste du VLAN 20
2. Vérifie le relais sur la sous-interface G0/0.20 de R1
3. Vérifie la route de retour du serveur vers 192.168.20.0/24
4. Corrige, puis renouvelle le bail du poste
5. Valide avec `show ip dhcp binding` sur le serveur

## Vérifie avec

```
show running-config interface g0/0.20
show ip route 192.168.20.0     (sur SRV-DHCP)
show ip dhcp binding
```

## Démarrer le lab

- **PnetLab / EVE-NG** : importe `topology/CCNA-LAB-1-7-DHCP-Relais.unl`. Les configurations de départ (avec la panne) se chargent au démarrage.
  Sur PnetLab et EVE-NG, le port GigabitEthernet0/0 de R1 a aussi l’adresse 192.0.2.1 : elle sert seulement à garder le port allumé (le routeur vIOS éteint au démarrage un port sans adresse IPv4). Ce n’est pas la panne, n’y touche pas. Dans Packet Tracer, elle n’existe pas.
  Sur PnetLab et EVE-NG, le switch SW1 a aussi la ligne `vtp mode transparent` : sans elle, le switch vIOS L2 ne crée pas au démarrage les VLAN de sa configuration. Ce n’est pas la panne, n’y touche pas.
- **Packet Tracer** : ouvre `topology/CCNA-LAB-1.7.pkt` (enregistré avec Packet Tracer 9.0.1 : une version plus ancienne peut refuser de l'ouvrir).
- Configurations : `configs/initial/` (départ, avec la panne) et `configs/final/` (corrigées).

## Solution

??? success "Afficher la solution"
    **Cause.** Deux pannes. 1) La sous-interface G0/0.20 de R1 n’a pas de `ip helper-address`. 2) SRV-DHCP n’a une route de retour que vers 192.168.10.0/24, pas vers 192.168.20.0/24.

    ```
    R1(config)# interface g0/0.20
    R1(config-subif)# ip helper-address 10.0.0.10
    SRV-DHCP(config)# ip route 192.168.20.0 255.255.255.0 10.0.0.1
    Sur le poste : ipconfig /renew
    ```

    **À retenir.** Corriger seulement le relais ne suffit pas : l’offre part du serveur mais ne trouve pas le chemin du retour. C’est pour ça qu’on valide après chaque correction.
