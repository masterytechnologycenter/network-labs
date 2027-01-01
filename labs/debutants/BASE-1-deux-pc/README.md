# BASE-1 · Deux PC, un seul switch

**Série :** Réseau pour débutants · **Niveau :** débutant · **Auteur :** Hilaire TCHOUATEU
**Équipements :** 2 PC virtuels (VPCS), 1 switch Cisco IOSv-L2, 1 routeur Cisco IOSv

<!-- import-lab -->
!!! download "Importer ce lab dans PNETLab"

    [:material-download: Télécharger le .zip](topology/BASE-1-Deux-PC.zip){ .md-button .md-button--primary }
    [Le fichier .unl seul](topology/BASE-1-Deux-PC.unl){ .md-button }

    Importe le `.zip` ou le `.unl`. Les images Cisco ne sont pas fournies.
<!-- /import-lab -->

**La situation :** Inès et Hugo sont branchés au même switch. Les câbles sont bons, et pourtant ils ne peuvent pas se parler.

**Ta mission :** faire communiquer les deux PC, sans changer leurs adresses IP. Le switch et le routeur sont déjà réglés.

## La topologie

![Topologie](diagrams/topology.png)

| Équipement | Adresse |
|---|---|
| PC-INES | 192.168.1.10/24 |
| PC-HUGO | 192.168.2.20/24 |
| ROUTEUR, port Gi0/0 | 192.168.1.1/24 |
| ROUTEUR, port Gi0/1 | 192.168.2.1/24 |

`/24` veut dire : les trois premiers nombres désignent le réseau, le dernier désigne la machine.

## 1. Importer et démarrer
Importe `BASE-1-Deux-PC.zip` dans PNETLab, démarre tous les équipements et attends environ 5 minutes.

## 2. Constater le problème
Sur PC-INES :

```text
ping 192.168.2.20
```

Lis bien la réponse : elle dit ce qui manque.

??? success "Solution"
    Hugo est dans un autre réseau. Le PC d'Inès cherche une sortie, la **passerelle** (gateway), et il n'en a pas. Hugo en a besoin aussi, pour répondre.

    Sur PC-INES :

    ```text
    ip 192.168.1.10/24 192.168.1.1
    ```

    Sur PC-HUGO :

    ```text
    ip 192.168.2.20/24 192.168.2.1
    ```

## 3. Vérifier
Sur PC-INES :

```text
ping 192.168.2.20
show arp
```

Le ping répond. Le tableau ARP contient l'adresse MAC de 192.168.1.1, le routeur, et pas celle de Hugo : pour sortir de son réseau, Inès remet ses messages au routeur.

## À retenir
- **Même réseau :** le switch suffit.
- **Autre réseau :** il faut router, et chaque PC doit connaître sa passerelle.
- **En entreprise :** on sépare en plus les réseaux sur le switch, avec des VLAN.
