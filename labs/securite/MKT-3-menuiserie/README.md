# MKT-3 · MikroTik : 400 km, un seul réseau

**Série :** Pare-feu par l'interface graphique · **Niveau :** débutant à intermédiaire · **Auteur :** Hilaire TCHOUATEU
**Version testée :** MikroTik RouterOS 7.25.3 (CHR, licence gratuite)

<!-- import-lab -->
!!! download "Importer ce lab dans PNETLab"

    [:material-download: Télécharger le .zip](topology/MKT-3-Menuiserie.zip){ .md-button .md-button--primary }
    [Le fichier .unl seul](topology/MKT-3-Menuiserie.unl){ .md-button }

    Importe le `.zip` ou le `.unl`. Les images des équipements ne sont pas fournies.
<!-- /import-lab -->

## Le ticket

Une menuiserie a un bureau et un atelier, à 400 km l'un de l'autre. L'atelier a coupé une porte avec un ancien plan : il ne peut pas joindre les postes du bureau. À relier, sans rien exposer sur Internet.

## Topologie

![Topologie du lab](diagrams/topology.png)

## Ce qu'il te faut
- **PNETLab**, installé depuis le site officiel : pnetlab.com.
- **MikroTik CHR 7.25.3**, gratuit sur le site officiel : mikrotik.com. Il sert deux fois : au bureau et à l'atelier.
- **Ta propre image Cisco vIOS**, obtenue légalement, pour INTERNET.
- Si tes images portent un autre nom, choisis-les dans les réglages de chaque appareil avant de démarrer.

## Les mots à connaître
- **VPN** (Virtual Private Network, réseau privé virtuel) : un tunnel chiffré à travers Internet.
- **WireGuard** : le nom du VPN utilisé ici.
- **Peer** : l'appareil d'en face, à l'autre bout du tunnel.
- **Clé publique, clé privée** : la publique se donne à l'autre côté. La privée ne quitte jamais l'appareil.

## Les adresses
| Appareil | Adresse |
|---|---|
| PC-BUREAU · PC-ATELIER | 192.168.10.20 · 192.168.20.20 |
| FW-BUREAU ether2 · ether3 | 192.168.10.1 · 203.0.113.2 |
| FW-ATELIER ether2 · ether3 | 192.168.20.1 · 198.51.100.2 |
| Tunnel : bureau · atelier | 10.99.0.1/30 · 10.99.0.2/30 |

## Démarrer
1. Importe `topology/MKT-3-Menuiserie.zip` (il contient le `.unl`) et démarre tous les appareils.
2. Compte 3 à 4 minutes pour INTERNET. Ouvre la console de FW-BUREAU : connecte-toi avec `admin+ct120w`, mot de passe vide, puis choisis ton mot de passe. Fais la même chose sur FW-ATELIER.
3. Colle [`configs/a-coller/FW-BUREAU.txt`](configs/a-coller/FW-BUREAU.txt) sur FW-BUREAU, et [`configs/a-coller/FW-ATELIER.txt`](configs/a-coller/FW-ATELIER.txt) sur FW-ATELIER.
4. Sur chacun, tape `/ip/address/print` : l'adresse de `ether1` vient de ton réseau. Ouvre-la dans ton navigateur et connecte-toi avec `admin`.

## Constater le problème
Sur PC-BUREAU :
```text
ping 192.168.20.20 -c 3
```
Aucune réponse de l'atelier : INTERNET ne connaît pas les réseaux privés.

## Ta mission
Relie les deux sites avec un tunnel WireGuard, dans l'interface graphique. Les deux postes doivent se répondre, dans les deux sens.

??? success "Solution"
    **Sur FW-BUREAU :**

    1. *WireGuard → New* : nom `wg-atelier`, Listen Port `13231`, OK. Les clés se créent toutes seules.
    2. *WireGuard → Peers → New* : interface `wg-atelier`, **clé publique de FW-ATELIER**, Endpoint `198.51.100.2`, Endpoint Port `13231`, Allowed Address `192.168.20.0/24`.
    3. *IP → Addresses → New* : `10.99.0.1/30` sur `wg-atelier`.
    4. *IP → Routes → New* : Dst. Address `192.168.20.0/24`, Gateway `10.99.0.2`.

    **Sur FW-ATELIER, la même chose en miroir :** nom `wg-bureau`, clé publique de FW-BUREAU, Endpoint `203.0.113.2`, Allowed Address `192.168.10.0/24`, adresse `10.99.0.2/30`, route `192.168.10.0/24` par `10.99.0.1`.

    Pour lire une clé publique : ouvre l'interface WireGuard et copie *Public Key*. Ne copie jamais *Private Key*.

    En commande, sur FW-BUREAU :
    ```text
    /interface/wireguard/add name=wg-atelier listen-port=13231
    /interface/wireguard/peers/add interface=wg-atelier public-key="CLE_PUBLIQUE_ATELIER" endpoint-address=198.51.100.2 endpoint-port=13231 allowed-address=192.168.20.0/24
    /ip/address/add address=10.99.0.1/30 interface=wg-atelier
    /ip/route/add dst-address=192.168.20.0/24 gateway=10.99.0.2
    ```

    En commande, sur FW-ATELIER :
    ```text
    /interface/wireguard/add name=wg-bureau listen-port=13231
    /interface/wireguard/peers/add interface=wg-bureau public-key="CLE_PUBLIQUE_BUREAU" endpoint-address=203.0.113.2 endpoint-port=13231 allowed-address=192.168.10.0/24
    /ip/address/add address=10.99.0.2/30 interface=wg-bureau
    /ip/route/add dst-address=192.168.10.0/24 gateway=10.99.0.1
    ```

## Vérifier
- Sur PC-BUREAU : `ping 192.168.20.20 -c 3` répond.
- Sur PC-ATELIER : `ping 192.168.10.20 -c 3` répond.
- Si le tout premier essai échoue, attends quelques secondes et relance-le.

> **En entreprise :** le pare-feu bloque souvent les entrées depuis Internet. Autorise alors le port UDP 13231 en `input`, et le trafic entre les deux réseaux en `forward`, **avant** les règles de refus, des deux côtés.
