# LAB 1.4 · Les postes IPv6 restent en link-local

| Objectif CCNA v2 | Packet Tracer | EVE-NG / PnetLab | Durée |
|---|---|---|---|
| 1.4 | ✓ complet | ✓ complet | 5 min |

![Topologie](diagrams/topology.png)

!!! danger "Le ticket"
    Les postes du réseau `2001:DB8:10::/64` n’ont qu’une adresse `FE80::`. Ils ne joignent pas le serveur IPv6.

## Ta mission

1. Vérifie les adresses du poste : link-local seulement ?
2. Contrôle `ipv6 unicast-routing` et l’adresse G0/0 de R1
3. Vérifie que R1 envoie ses annonces de routeur (RA)
4. Corrige, puis contrôle la route vers `2001:DB8:20::/64`
5. Valide : ping IPv6 du serveur depuis PC1

## Vérifie avec

```
show ipv6 interface brief
show running-config | include ipv6 unicast
show ipv6 route
```

## Démarrer le lab

- **PnetLab / EVE-NG** : importe `topology/CCNA-LAB-1-4-IPv6.unl`. Les configurations de départ (avec la panne) se chargent au démarrage.
  Sur PnetLab et EVE-NG, chaque port de R1 et de R2 a aussi une adresse 192.0.2.x (IPv4) : elle sert seulement à garder le port allumé (le routeur vIOS éteint au démarrage un port sans adresse IPv4). Ce n’est pas la panne, n’y touche pas. Dans Packet Tracer, elle n’existe pas.
- **Packet Tracer** : ouvre `topology/CCNA-LAB-1.4.pkt` (enregistré avec Packet Tracer 9.0.1 : une version plus ancienne peut refuser de l'ouvrir).
- Configurations : `configs/initial/` (départ, avec la panne) et `configs/final/` (corrigées).

## Solution

??? success "Afficher la solution"
    **Cause.** R1 n’a pas `ipv6 unicast-routing` : il ne route pas l’IPv6 et n’envoie pas d’annonces RA, donc pas de SLAAC ni de passerelle pour les postes. Et il lui manque la route vers 2001:DB8:20::/64.

    ```
    R1(config)# ipv6 unicast-routing
    R1(config)# ipv6 route 2001:DB8:20::/64 2001:DB8:12::2
    R1# show ipv6 interface g0/0
    ```

    **À retenir.** Une fois activé, R1 annonce 2001:DB8:10::/64 ; les postes construisent leur adresse et prennent la link-local de R1 comme passerelle.
