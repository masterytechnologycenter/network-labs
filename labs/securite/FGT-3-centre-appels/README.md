# FGT-3 · Internet marche, mais les appels hachent

**Série :** Pare-feu par l'interface graphique · **Niveau :** débutant à intermédiaire · **Auteur :** Hilaire TCHOUATEU
**Version testée :** FortiGate 7.2.0

<!-- import-lab -->
!!! download "Importer ce lab dans PNETLab"

    [:material-download: Télécharger le .zip](topology/FGT-3-Centre-Appels.zip){ .md-button .md-button--primary }
    [Le fichier .unl seul](topology/FGT-3-Centre-Appels.unl){ .md-button }

    Importe le `.zip` ou le `.unl`. Les images FortiGate et Cisco ne sont pas fournies.
<!-- /import-lab -->

## Le ticket

Un centre d'appels a deux lignes Internet. Les pages s'ouvrent, mais les voix sont hachées : la ligne 1 est saturée, et la ligne 2 ne sert à rien.

## Topologie

![Topologie du lab](diagrams/topology.png)

## Ce qu'il te faut
- **PNETLab**, installé depuis le site officiel : pnetlab.com.
- **Ta propre image FortiGate 7.2**, obtenue légalement. Ce lab ne contient aucune image et ne dit pas où en trouver.
- **Ta propre image de routeur Cisco vIOS**, qui joue le rôle des deux opérateurs.
- Le nom de l'image dans le lab est `fortinet-FGT-v7.2.0-build1157`. Si la tienne porte un autre nom, choisis-la dans les réglages de FW avant de démarrer.

## Les adresses
| Appareil | Adresse |
|---|---|
| POSTE-APPELS | 192.168.70.25 |
| Service d'appels | 198.51.100.10 |
| FW ligne 1 · ligne 2 | 203.0.113.1 · 192.0.2.1 |
| FW postes | 192.168.70.1 |

## Démarrer
1. Importe `topology/FGT-3-Centre-Appels.zip` (il contient le `.unl`) et démarre tous les appareils.
2. Ouvre la console de FW. Connecte-toi avec `admin`, mot de passe vide, puis choisis ton mot de passe.
3. Colle le contenu de [`configs/a-coller/FW.txt`](configs/a-coller/FW.txt). Les postes sont déjà réglés.
4. Tape `get system interface physical port1` : tu lis l'adresse donnée par ton réseau. Ouvre-la dans ton navigateur.

> **Pour le lab seulement :** la page est ouverte en `http` sur le port de gestion. En entreprise, on garde `https` et on limite l'accès aux administrateurs.

## Constater la panne
Attends environ 5 minutes que le routeur soit prêt. Sur POSTE-APPELS :
```text
ping 198.51.100.10 -c 20
```
Le temps de réponse est très élevé, souvent entre 200 et 450 ms, et des paquets se perdent. Le lab simule la surcharge en envoyant du trafic en continu sur la ligne 1.

Le premier test répond vite ? Relance-le quelques secondes plus tard.

## Ta mission
Fais mesurer les deux lignes par le pare-feu, puis fais-lui choisir **tout seul** la meilleure pour les appels.

??? success "Solution"
    1. **Network → SD-WAN → Performance SLAs → Create New** : nom `Qualite_Appels`, protocole `Ping`, serveur `198.51.100.10`.
    2. **SD-WAN Rules → Create New** : nom `Appels`, source `RESEAU-POSTES`, destination `all`, stratégie **Best Quality**, les deux lignes, mesure `Qualite_Appels`, critère `Latency`.

## Vérifier
- Dans **SD-WAN Rules**, la coche est à côté de `LIGNE-2`.
- Le même ping revient à quelques millisecondes, sans perte.
