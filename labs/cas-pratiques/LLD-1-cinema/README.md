# LLD-1 · Deux routeurs, et tout s'arrête quand même

**Série :** L'erreur est dans le plan · **Niveau :** débutant à CCNA · **Auteur :** Hilaire TCHOUATEU
**Équipements :** routeurs et switch Cisco IOSv

<!-- import-lab -->
!!! download "Importer ce lab dans PNETLab"

    [:material-download: Télécharger le .zip](topology/LLD-1-Cinema.zip){ .md-button .md-button--primary }
    [Le fichier .unl seul](topology/LLD-1-Cinema.unl){ .md-button }

    Importe le `.zip` ou le `.unl`. Les images Cisco ne sont pas fournies.
<!-- /import-lab -->

**Le ticket :** « Samedi soir, un routeur est tombé en panne. On en a pourtant deux ! Mais toutes les caisses du cinéma se sont arrêtées. »

**Ta mission :** les caisses doivent continuer à joindre le serveur de paiement, même quand R1 est éteint.

## La topologie

![Topologie](diagrams/topology.png)

| Équipement | Adresse | Rôle |
|---|---|---|
| R1 | 10.20.10.2/24 | Routeur qui travaille |
| R2 | 10.20.10.3/24 | Routeur de secours |
| Adresse partagée (HSRP) | 10.20.10.1 | Tenue par le routeur qui travaille |
| SRV-DHCP | 10.20.10.4/24 | Donne leurs réglages aux caisses (un routeur Cisco joue ce rôle) |
| SW-CINEMA | – | Switch des caisses, VLAN 10 |
| BANQUE | 192.0.2.10 | Serveur de paiement |

**HSRP** (Hot Standby Router Protocol) permet à deux routeurs de partager une même adresse. **DHCP** donne à chaque caisse son adresse et sa passerelle, la porte de sortie de son réseau.

## 1. Importer et démarrer
Importe `LLD-1-Cinema.zip` dans PNETLab, démarre tous les équipements et attends environ 5 minutes.

## 2. Vérifier que tout marche
Sur CAISSE1 et CAISSE2 :

```text
ip dhcp
ping 192.0.2.10
```

Si `ip dhcp` affiche seulement `DDD`, attends quelques secondes et relance la commande : le serveur finit de démarrer.

## 3. Provoquer la panne
Éteins R1 (clic droit, puis **Stop**). Attends 15 secondes et relance le ping depuis CAISSE1. Vérifie ensuite que R2 a pris le relais :

```text
show standby brief
```

Cherche pourquoi les caisses restent bloquées avant de lire la suite. Indice : `show ip` sur une caisse.

??? success "Solution"
    Les caisses visent `10.20.10.2`, l'adresse de R1, au lieu de `10.20.10.1`, l'adresse partagée. Sur SRV-DHCP :

    ```text
    enable
    configure terminal
    ip dhcp pool CAISSES
     default-router 10.20.10.1
    end
    write memory
    ```

    Sur chaque caisse, redemande les réglages, puis teste :

    ```text
    ip dhcp
    ping 192.0.2.10
    ```

    Le ping passe alors que R1 est toujours éteint. En entreprise, un poste garde ses anciens réglages jusqu'au renouvellement de son bail : il faut le redémarrer ou renouveler son adresse.
