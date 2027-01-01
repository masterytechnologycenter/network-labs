# BASE-2 · Deux box, la même adresse

**Série :** Réseau pour débutants · **Niveau :** débutant · **Auteur :** Hilaire TCHOUATEU
**Équipements :** 3 PC virtuels (VPCS, dont un joue le site), 2 routeurs Cisco IOSv (les box), 1 switch Cisco IOSv-L2 (l'opérateur)

<!-- import-lab -->
!!! download "Importer ce lab dans PNETLab"

    [:material-download: Télécharger le .zip](topology/BASE-2-Meme-Adresse.zip){ .md-button .md-button--primary }
    [Le fichier .unl seul](topology/BASE-2-Meme-Adresse.unl){ .md-button }

    Importe le `.zip` ou le `.unl`. Les images Cisco ne sont pas fournies.
<!-- /import-lab -->

**La situation :** ta box et celle de ton voisin ont la même adresse, 192.168.1.1, et vos deux PC aussi. Chez toi, le site répond. Chez ton voisin, rien.

**Ta mission :** trouver ce qui manque à la box du voisin, sans changer aucune adresse. Ta box est le modèle qui marche.

## La topologie

![Topologie](diagrams/topology.png)

| Équipement | Dedans (privée) | Dehors (publique) |
|---|---|---|
| PC-TOI et PC-VOISIN | 192.168.1.10/24 | |
| BOX-TOI | 192.168.1.1/24 | 203.0.113.7/24 |
| BOX-VOISIN | 192.168.1.1/24 | 203.0.113.58/24 |
| SITE | | 203.0.113.100/24 |

Dans ce lab, un switch remplace le réseau de l'opérateur, qui est bien plus grand en vrai. Les adresses 203.0.113.x sont réservées aux exemples.

## 1. Importer et démarrer
Importe `BASE-2-Meme-Adresse.zip` dans PNETLab, démarre tous les équipements et attends environ 10 minutes.

## 2. Constater le problème
Sur PC-TOI, puis sur PC-VOISIN :

```text
ping 203.0.113.100
```

Compare ensuite les deux box :

```text
enable
show running-config | include nat
show ip nat translations
```

??? success "Solution"
    Le message du voisin sort avec son adresse privée, 192.168.1.10. Le site ne peut pas répondre à cette adresse : elle ne circule pas sur Internet. Il manque la règle de **NAT**, la traduction d'adresse.

    Sur BOX-VOISIN :

    ```text
    enable
    configure terminal
    ip nat inside source list 1 interface GigabitEthernet0/1 overload
    end
    ```

## 3. Vérifier
Sur PC-VOISIN, relance le ping : le site répond. Sur BOX-VOISIN :

```text
show ip nat translations
```

Tu lis les deux adresses sur la même ligne : 203.0.113.58 dehors (Inside global), 192.168.1.10 dedans (Inside local).

## 4. Pour aller plus loin : le vrai conflit
Sur PC-TOI, essaie de prendre l'adresse de la box :

```text
ip 192.168.1.1/24
```

Lis la réponse, puis remets la bonne adresse :

```text
ip 192.168.1.10/24 192.168.1.1
```

Si le PC ne répond plus après cet essai, arrête-le puis redémarre-le.

## À retenir
- **Adresse privée :** elle sert dans ton réseau. Elle peut exister dans des millions de maisons.
- **Adresse publique :** c'est elle que le site voit.
- **NAT :** la box remplace la première par la seconde, et note qui a demandé.
