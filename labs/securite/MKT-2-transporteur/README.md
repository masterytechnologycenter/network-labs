# MKT-2 · MikroTik : six portes ouvertes sur Internet

**Série :** Pare-feu par l'interface graphique · **Niveau :** débutant à intermédiaire · **Auteur :** Hilaire TCHOUATEU
**Version testée :** MikroTik RouterOS 7.25.3 (CHR, licence gratuite)

<!-- import-lab -->
!!! download "Importer ce lab dans PNETLab"

    [:material-download: Télécharger le .zip](topology/MKT-2-Transporteur.zip){ .md-button .md-button--primary }
    [Le fichier .unl seul](topology/MKT-2-Transporteur.unl){ .md-button }

    Importe le `.zip` ou le `.unl`. Les images des équipements ne sont pas fournies.
<!-- /import-lab -->

## Le ticket

Chez un transporteur, tout marche. Mais un audit signale que le pare-feu répond à n'importe qui depuis Internet. À corriger, sans bloquer le bureau.

## Topologie

![Topologie du lab](diagrams/topology.png)

## Ce qu'il te faut
- **PNETLab**, installé depuis le site officiel : pnetlab.com.
- **MikroTik CHR 7.25.3**, gratuit sur le site officiel : mikrotik.com.
- **Tes propres images Cisco vIOS et vIOS-L2**, obtenues légalement, pour INTERNET et SW1.
- Si tes images portent un autre nom, choisis-les dans les réglages de chaque appareil avant de démarrer.

## Les adresses
| Appareil | Adresse |
|---|---|
| BUREAU | 192.168.10.20 |
| ATELIER | 192.168.10.30 |
| FW-TRANSPORT ether2 · ether3 | 192.168.10.1 · 203.0.113.2 |
| INTERNET (joue le rôle de l'inconnu) | 203.0.113.1 |

## Démarrer
1. Importe `topology/MKT-2-Transporteur.zip` (il contient le `.unl`) et démarre tous les appareils.
2. Attends que l'horloge disparaisse sur INTERNET : compte 3 à 4 minutes. Ouvre ensuite la console de FW-TRANSPORT. Connecte-toi avec `admin+ct120w`, mot de passe vide, puis choisis ton mot de passe. La fin du nom évite un affichage illisible.
3. Colle le contenu de [`configs/a-coller/FW-TRANSPORT.txt`](configs/a-coller/FW-TRANSPORT.txt).
4. Tape `/ip/address/print` : l'adresse de `ether1` vient de ton réseau. Ouvre-la dans ton navigateur et connecte-toi avec `admin`.

## Constater le problème
Sur INTERNET, essaie les portes une par une :
```text
enable
telnet 203.0.113.2 23
telnet 203.0.113.2 8291
```
`Open` veut dire que la porte répond. Pour sortir : `Ctrl + Maj + 6`, puis `x`, puis tape `disconnect`.

Les portes à tester : 21 (FTP), 22 (SSH), 23 (Telnet), 80 (Web), 8291 (WinBox) et 8728 (API).

## Ta mission
Dans l'interface graphique, coupe les services inutiles, puis ferme le côté Internet. **Le bureau doit garder l'accès au pare-feu.**

??? success "Solution"
    **Couper les services inutiles :** *IP → Services*, coche `api`, `api-ssl`, `ftp` et `telnet`, puis *Disable*.

    **Fermer le côté Internet :** *IP → Firewall → New*
    - Chain : `input` (tout ce qui vise le pare-feu lui-même)
    - In. Interface : `ether3` (le port d'Internet)
    - Action : `drop`
    - OK

    En commande :
    ```text
    /ip/service/disable api,api-ssl,ftp,telnet
    /ip/firewall/filter/add chain=input in-interface=ether3 action=drop
    ```

    La règle `Reponses-attendues`, déjà au-dessus, laisse passer les réponses aux demandes faites par le pare-feu lui-même.

## Vérifier
- Sur INTERNET, plus aucune des six portes ne répond.
- Sur BUREAU, WinBox répond toujours :
```text
ping 192.168.10.1 -P 6 -p 8291 -c 1
```

> **Attention :** la règle vise seulement le port d'Internet. Une règle `drop` sans *In. Interface* te couperait aussi l'accès au pare-feu. Beaucoup de routeurs MikroTik ont déjà des règles d'usine : garde-les. Certains modèles professionnels, comme la série CCR, peuvent arriver sans.
