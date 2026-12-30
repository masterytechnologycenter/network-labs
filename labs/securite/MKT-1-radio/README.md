# MKT-1 · MikroTik : un seul poste prend tout Internet

**Série :** Pare-feu par l'interface graphique · **Niveau :** débutant à intermédiaire · **Auteur :** Hilaire TCHOUATEU
**Version testée :** MikroTik RouterOS 7.25.3 (CHR, licence gratuite)

<!-- import-lab -->
!!! download "Importer ce lab dans PNETLab"

    [:material-download: Télécharger le .zip](topology/MKT-1-Radio.zip){ .md-button .md-button--primary }
    [Le fichier .unl seul](topology/MKT-1-Radio.unl){ .md-button }

    Importe le `.zip` ou le `.unl`. Les images des équipements ne sont pas fournies.
<!-- /import-lab -->

## Le ticket

Une radio locale est en direct. D'un coup, la voix se hache. Personne n'a touché au studio, et la ligne Internet n'est pas en panne.

## Topologie

![Topologie du lab](diagrams/topology.png)

## Ce qu'il te faut
- **PNETLab**, installé depuis le site officiel : pnetlab.com.
- **MikroTik CHR 7.25.3**, gratuit sur le site officiel : mikrotik.com. Sa licence gratuite limite chaque port à 1 Mbit/s en envoi : c'est notre petite ligne Internet.
- **Tes propres images Cisco vIOS et vIOS-L2**, obtenues légalement, pour INTERNET, MONTAGE et SW1. Ici, un routeur joue le rôle du poste de montage, parce qu'il sait remplir la ligne.
- Si tes images portent un autre nom, choisis-les dans les réglages de chaque appareil avant de démarrer.

## Les adresses
| Appareil | Adresse |
|---|---|
| STUDIO | 192.168.10.20 |
| MONTAGE | 192.168.10.50 |
| FW-RADIO ether2 · ether3 | 192.168.10.1 · 203.0.113.2 |
| Machine à joindre sur Internet | 192.0.2.10 |

## Démarrer
1. Importe `topology/MKT-1-Radio.zip` (il contient le `.unl`) et démarre tous les appareils.
2. Attends que l’horloge disparaisse sur INTERNET et MONTAGE : leur configuration se charge, compte 3 à 4 minutes. Ouvre ensuite la console de FW-RADIO. Connecte-toi avec `admin+ct120w`, mot de passe vide, puis choisis ton mot de passe. La fin du nom évite un affichage illisible.
3. Colle le contenu de [`configs/a-coller/FW-RADIO.txt`](configs/a-coller/FW-RADIO.txt).
4. Tape `/ip/address/print` : l'adresse de `ether1` vient de ton réseau. Ouvre-la dans ton navigateur et connecte-toi avec `admin`.

## Constater la panne
1. Sur STUDIO, ligne libre :
```text
ping 192.0.2.10 -c 6
```
Tu lis quelques millisecondes.

2. Sur MONTAGE, lance le gros envoi :
```text
enable
ping 192.0.2.10 size 1400 repeat 1000000 timeout 0
```
3. Refais le ping du studio : environ 110 ms, et des réponses se perdent.

## Ta mission
Dans l'interface graphique, trouve **quel poste** remplit la ligne, puis limite-le **sans le couper**.

??? success "Solution"
    **Trouver :** *Tools → Torch*, interface `ether2`, *Start*. L'adresse `192.168.10.50` demande environ 3 Mbit/s.

    **Limiter :** *Queues → Simple Queues → New*
    - Name : `Poste-Montage`
    - Target : `192.168.10.50`
    - Max Limit : `256k` en envoi et `256k` en réception
    - OK

    En commande :
    ```text
    /queue/simple/add name=Poste-Montage target=192.168.10.50/32 max-limit=256k/256k
    ```

## Vérifier
- Le studio retrouve quelques millisecondes, sans perte, **pendant que l'envoi continue**.
- Dans la file `Poste-Montage`, onglet *Traffic*, le débit reste sous 256 kbit/s.
- Pour arrêter l'envoi sur MONTAGE : `Ctrl + Maj + 6`.

> **Attention :** sur un MikroTik de bureau, la configuration d'usine contient souvent une règle **FastTrack**. Les connexions qu'elle accélère ne passent pas par les files simples. Il faut alors désactiver cette règle, ou en exclure le poste.
