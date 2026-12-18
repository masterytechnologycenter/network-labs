# LAB 1.6 · Trois postes, trois plaintes

| Objectif CCNA v2 | Packet Tracer | EVE-NG / PnetLab | Durée |
|---|---|---|---|
| 1.6 | fichier `.pkt` bientôt disponible | ✓ complet (PC1 et PC3 en VPCS, PC2 = vrai poste Ubuntu) | 5 min |

![Topologie](diagrams/topology.png)

!!! danger "Le ticket"
    Trois plaintes au service compta. PC1 : « pas d’Internet ». PC2 : « l’intranet ne s’ouvre pas ». PC3 : « plus rien du tout ». Les autres postes vont bien.

## Ta mission

1. Sur chaque poste, relève IP, masque, passerelle et DNS
2. Applique l’ordre : lien, adresse, passerelle, au-delà, nom
3. Trouve la cause de chaque plainte (une par poste)
4. Corrige, puis renouvelle le bail de PC3
5. Valide : ping de 203.0.113.1 et nom résolu sur les 3 postes

## Vérifie avec

```
ipconfig /all
ping 192.168.10.1   ·   ping 203.0.113.1
nslookup intranet.mastery.lab
show interfaces fa0/3 switchport   (SW1)
```

## Démarrer le lab

- **PnetLab / EVE-NG** : importe `topology/CCNA-LAB-1-6-Client.unl`. Les configurations de départ (avec la panne) se chargent au démarrage.
  Sur PnetLab et EVE-NG, le switch SW1 a aussi la ligne `vtp mode transparent` : sans elle, le switch vIOS L2 ne crée pas au démarrage les VLAN de sa configuration. Ce n’est pas la panne, n’y touche pas.
  PC2 est un vrai poste Ubuntu : règle-le une fois au démarrage avec [docs/PC2-LINUX.md](docs/PC2-LINUX.md).
- **Packet Tracer** : le fichier `.pkt` de ce lab arrive très bientôt sur cette page. En attendant, fais le lab dans EVE-NG ou PnetLab.
- Configurations : `configs/initial/` (départ, avec la panne) et `configs/final/` (corrigées).

## Solution

??? success "Afficher la solution"
    **Cause.** PC1 : passerelle 192.168.10.254 au lieu de .1 : le réseau local répond, rien au-delà. PC2 : serveur DNS 192.168.10.35 au lieu de .53 : les adresses IP répondent, pas les noms. PC3 : adresse en 169.254.x.x : aucune réponse DHCP, car son port Fa0/3 est dans le VLAN 99, où il n’y a pas de DHCP.

    ```
    PC1 : passerelle 192.168.10.1
    PC2 : DNS 192.168.10.53
    SW1(config)# interface fa0/3
    SW1(config-if)# switchport access vlan 10
    PC3 : ipconfig /renew
    ```

    **À retenir.** Chaque plainte s’arrête à une étape différente : la passerelle pour PC1, le nom pour PC2, l’adresse pour PC3. C’est le même ordre sous Windows, macOS ou Linux ; seules les commandes changent.
