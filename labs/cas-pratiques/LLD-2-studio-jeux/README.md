# LLD-2 · Ce vieux switch commande tout

**Série :** L'erreur est dans le plan · **Niveau :** débutant à CCNA · **Auteur :** Hilaire TCHOUATEU
**Équipements :** switchs Cisco IOSv-L2

<!-- import-lab -->
!!! download "Importer ce lab dans PNETLab"

    [:material-download: Télécharger le .zip](topology/LLD-2-Studio-Jeux.zip){ .md-button .md-button--primary }
    [Le fichier .unl seul](topology/LLD-2-Studio-Jeux.unl){ .md-button }

    Importe le `.zip` ou le `.unl`. Les images Cisco ne sont pas fournies.
<!-- /import-lab -->

**Le ticket :** « Notre jeu sort ce soir, mais les fichiers arrivent dix fois trop lentement chez les graphistes. Aucun câble n'est coupé. »

**Ta mission :** le trafic entre le serveur et les graphistes doit passer par le lien rapide entre les deux cœurs.

## La topologie

![Topologie](diagrams/topology.png)

| Équipement | Rôle |
|---|---|
| SW-CORE1, SW-CORE2 | Les deux cœurs du réseau, reliés par le lien rapide |
| SW-ACCUEIL | Le vieux switch de l'accueil, relié à chaque cœur |
| SRV-FICHIERS | Serveur, 10.10.10.10/24, VLAN 10 |
| PC-ART1 | Poste d'un graphiste, 10.10.10.50/24, VLAN 10 |

**STP** (Spanning Tree Protocol) empêche les messages de tourner sans fin entre les switchs : ils élisent un chef, la **racine**, et ferment un côté de la boucle.

Un lab virtuel ne ralentit pas vraiment les liens. Ceux de l'accueil ont donc un coût STP de 19, celui d'un lien à 100 Mbit/s. Le lien entre les cœurs garde un coût de 4, celui d'un lien à 1 Gbit/s. Tu ne mesures pas une vitesse : tu suis le chemin.

## 1. Importer et démarrer
Importe `LLD-2-Studio-Jeux.zip` dans PNETLab, démarre tous les équipements et attends environ 5 minutes.

## 2. Suivre le chemin
Depuis PC-ART1 :

```text
ping 10.10.10.10
```

Le ping passe, mais par où ? Sur SW-CORE1 et sur SW-CORE2 :

```text
enable
show spanning-tree vlan 10
```

Sur SW-CORE2, le port `Gi0/0` vers SW-CORE1 est bloqué (`Altn BLK`). Le trafic fait donc le tour par l'accueil.

Cherche quel switch est la racine, et pourquoi, avant de lire la suite. Indice : compare les trois priorités, puis les trois adresses MAC.

??? success "Solution"
    Les trois switchs ont la même priorité. La plus petite adresse MAC gagne, et c'est celle de SW-ACCUEIL. Sur SW-CORE1 :

    ```text
    enable
    configure terminal
    spanning-tree vlan 10 root primary
    end
    write memory
    ```

    Vérifie, puis relance le ping depuis PC-ART1 :

    ```text
    show spanning-tree vlan 10
    ```

    - SW-CORE1 affiche `This bridge is the root`.
    - Sur SW-CORE2, `Gi0/0` est passé en `Root FWD` : le lien rapide est ouvert.
    - Sur SW-ACCUEIL, le port vers SW-CORE2 est bloqué à son tour.

    La commande affiche 32778 et 24586 au lieu de 32768 et 24576 : le switch ajoute le numéro du VLAN, ici 10.

    **Pour aller plus loin :** `spanning-tree vlan 10 root secondary` sur SW-CORE2 choisit aussi le chef de secours.
