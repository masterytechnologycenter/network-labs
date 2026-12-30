# FGT-2 · Le site est en ligne, mais les clients ne le voient pas

**Série :** Pare-feu par l'interface graphique · **Niveau :** débutant à intermédiaire · **Auteur :** Hilaire TCHOUATEU
**Version testée :** FortiGate 7.2.0

<!-- import-lab -->
!!! download "Importer ce lab dans PNETLab"

    [:material-download: Télécharger le .zip](topology/FGT-2-Fleurs.zip){ .md-button .md-button--primary }
    [Le fichier .unl seul](topology/FGT-2-Fleurs.unl){ .md-button }

    Importe le `.zip` ou le `.unl`. L'image FortiGate n'est pas fournie.
<!-- /import-lab -->

## Le ticket

Un grossiste en fleurs vient de mettre son site en ligne. Le serveur fonctionne, mais aucun client ne peut l'ouvrir depuis Internet.

## Topologie

![Topologie du lab](diagrams/topology.png)

## Ce qu'il te faut
- **PNETLab**, installé depuis le site officiel : pnetlab.com.
- **Ta propre image FortiGate 7.2**, obtenue légalement. Ce lab ne contient aucune image et ne dit pas où en trouver.
- Le nom de l'image dans le lab est `fortinet-FGT-v7.2.0-build1157`. Si la tienne porte un autre nom, choisis-la dans les réglages de FW avant de démarrer.

## Les adresses
| Appareil | Adresse |
|---|---|
| CLIENT (Internet simulé) | 203.0.113.77 |
| SERVEUR-WEB | 192.168.50.20 |
| Adresse publique du site | 203.0.113.10 |
| FW port2 · port3 | 203.0.113.1 · 192.168.50.1 |

## Démarrer
1. Importe `topology/FGT-2-Fleurs.zip` (il contient le `.unl`) et démarre tous les appareils.
2. Ouvre la console de FW. Connecte-toi avec `admin`, mot de passe vide, puis choisis ton mot de passe.
3. Colle le contenu de [`configs/a-coller/FW.txt`](configs/a-coller/FW.txt). Les postes sont déjà réglés.
4. Tape `get system interface physical port1` : tu lis l'adresse donnée par ton réseau. Ouvre-la dans ton navigateur.

> **Pour le lab seulement :** la page est ouverte en `http` sur le port de gestion. En entreprise, on garde `https` et on limite l'accès aux administrateurs.

## Constater la panne
Sur CLIENT :
```text
ping 203.0.113.10 -P 6 -p 443 -c 2
```
Résultat : `host (203.0.113.10) not reachable`.

## Ta mission
Rends le site visible en HTTPS depuis Internet, **et rien d'autre**. Il te faut deux choses : une adresse publique qui mène au serveur, puis une règle.

??? success "Solution"
    1. **Policy & Objects → Virtual IPs → Create New → Virtual IP** : nom `Site-Web-Public`, interface `INTERNET`, adresse externe `203.0.113.10`, adresse interne `192.168.50.20`, **Port Forwarding** activé, port `443` vers `443`.
    2. **Firewall Policy → Create New** : nom `Clients-vers-Site`, de `INTERNET` vers `SERVEURS`, source `all`, destination `Site-Web-Public`, service `HTTPS`, **NAT désactivé** pour garder la vraie adresse des clients.

## Vérifier
- La même commande affiche `Connect 443@203.0.113.10`.
- Avec `-p 80`, la réponse reste `timeout`.
