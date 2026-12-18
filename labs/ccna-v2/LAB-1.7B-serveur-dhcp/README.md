# LAB 1.7 B · Le nouveau poste se dispute l'adresse de l'imprimante

| Objectif CCNA v2 | Packet Tracer | EVE-NG / PnetLab | Durée |
|---|---|---|---|
| 1.7 (serveur DHCPv4 sur IOS) | fichier `.pkt` bientôt disponible | ✓ complet (vIOS, VPCS) | 10 min |

![Topologie](diagrams/topology.png)

!!! danger "Le ticket"
    Lundi, l'imprimante du 3e étage (adresse fixe 192.168.30.2) était éteinte quand le nouveau poste PC31 a démarré. Depuis qu'on l'a rallumée, un jour c'est l'imprimante qui marche, un jour c'est le poste. Au 2e étage, les postes ont bien une adresse, mais n'ouvrent rien en dehors de l'étage.

## Ta mission (la méthode en 5 étapes)

1. **Le symptôme.** Sur PC31, PC21 et IMP3 : quelle adresse, quel masque, quelle passerelle ? Deux plaintes, deux étages : traite-les séparément.
2. **Les preuves.** Sur R1 : la configuration des deux pools, les baux attribués, les conflits détectés.
3. **La couche.** Les postes ont une adresse : la panne n'est ni dans le câble ni dans le relais. Elle est dans ce que le serveur DHCP distribue.
4. **Une correction à la fois.** D'abord protéger les adresses fixes du 3e étage, puis donner une passerelle au 2e étage.
5. **La validation.** PC31 reçoit une adresse hors de la plage réservée, IMP3 garde 192.168.30.2 ; PC21 a la passerelle 192.168.20.1 et joint 192.168.30.1.

## Vérifie avec

```
show running-config | section dhcp
show ip dhcp pool
show ip dhcp binding
show ip dhcp conflict
ipconfig /all          (sur les PC, ou « show ip » dans VPCS)
```

## Démarrer le lab

- **Packet Tracer** : le fichier `.pkt` de ce lab arrive très bientôt sur cette page. En attendant, fais le lab dans EVE-NG ou PnetLab.
- **PnetLab / EVE-NG** : importe `topology/CCNA-LAB-1-7B-Serveur-DHCP.unl`. Démarre tout **sauf IMP3**, attends que PC31 ait son adresse, puis démarre IMP3.
- Configurations : `configs/initial/` et `configs/final/`.

## Solution

??? success "Afficher la solution"
    **Cause.** Deux oublis dans le serveur DHCP de R1.

    1. **Aucune plage exclue pour le 3e étage.** Le pool ETAGE3 distribue toute la plage, y compris 192.168.30.2, l'adresse fixe de l'imprimante. Imprimante éteinte, le contrôle par ping du serveur ne voit rien : l'adresse part chez PC31. Imprimante allumée, le serveur détecte le conflit, met l'adresse de côté (`show ip dhcp conflict`) et en donne une autre.
    2. **Le pool ETAGE2 n'a pas de `default-router`.** Les postes du 2e étage ont une adresse sans passerelle : ils joignent leur réseau, rien au-delà.

    ```
    R1(config)# ip dhcp excluded-address 192.168.30.1 192.168.30.20
    R1(config)# ip dhcp pool ETAGE2
    R1(dhcp-config)# default-router 192.168.20.1
    R1(dhcp-config)# end
    R1# clear ip dhcp binding 192.168.30.2
    R1# clear ip dhcp conflict *
    Postes : redemander une adresse (ipconfig /release puis /renew, ou « dhcp » dans VPCS)
    ```

    **À retenir.**

    - **Toujours exclure les adresses fixes** (passerelle, imprimantes, serveurs) **avant** de créer le pool. L'adresse de l'interface du routeur est exclue d'office, pas les autres.
    - **Le serveur DHCP d'IOS teste chaque adresse par ping** (2 paquets) avant de la donner. En cas de réponse, il range l'adresse dans les conflits et ne la distribue plus tant que l'administrateur ne l'a pas libérée (`clear ip dhcp conflict`). Ce test ne protège pas une machine éteinte.
    - **Un pool sans `default-router`** donne des postes qui « ont du réseau » mais ne sortent pas de leur sous-réseau. C'est le même symptôme qu'une mauvaise passerelle saisie à la main (lab 1.6).
    - **Pour aller plus loin (client DHCP sur IOS).** `interface vlan 1`, `ip address dhcp` et `no shutdown` sur SW3 : le switch obtient son adresse de gestion auprès de R1. Vérifie avec `show ip interface brief` et `show ip dhcp binding`.

## Sources

- Cisco, *IP Addressing: DHCP Configuration Guide, Cisco IOS Release 15M&T*, chapitre « Configuring the Cisco IOS DHCP Server » : `ip dhcp excluded-address`, `default-router`, ping de 2 paquets avant attribution, conflits retirés du pool, adresse de l'interface exclue automatiquement, `show ip dhcp conflict`, `clear ip dhcp conflict`. https://www.cisco.com/c/en/us/td/docs/ios-xml/ios/ipaddr_dhcp/configuration/15-mt/dhcp-15-mt-book/config-dhcp-server.html
