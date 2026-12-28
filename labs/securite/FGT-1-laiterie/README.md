# FGT-1 · FortiGate : la règle existe, mais elle bloque quand même

**Série :** Pare-feu par l'interface graphique · **Niveau :** débutant à intermédiaire · **Auteur :** Hilaire TCHOUATEU
**Version testée :** FortiGate 7.2.0

<!-- import-lab -->
!!! download "Importer ce lab dans PNETLab"

    [:material-download: Télécharger le .zip](topology/FGT-1-Laiterie.zip){ .md-button .md-button--primary }
    [Le fichier .unl seul](topology/FGT-1-Laiterie.unl){ .md-button }

    Importe le `.zip` ou le `.unl`. L'image FortiGate n'est pas fournie.
<!-- /import-lab -->

## Le ticket

Dans une laiterie, la machine qui remplit les bouteilles est en panne. Le technicien veut s'y connecter, mais le pare-feu le bloque. Pourtant, une règle l'autorise.

## Topologie

![Topologie du lab](diagrams/topology.png)

## Ce qu'il te faut
- **PNETLab**, installé depuis le site officiel : pnetlab.com.
- **Ta propre image FortiGate 7.2**, obtenue légalement. Ce lab ne contient aucune image et ne dit pas où en trouver.
- Le nom de l'image dans le lab est `fortinet-FGT-v7.2.0-build1157`. Si la tienne porte un autre nom, choisis-la dans les réglages de FW avant de démarrer.

## Les adresses
| Appareil | Adresse |
|---|---|
| TECHNICIEN | 192.168.40.10 |
| MACHINE-LAIT | 192.168.30.20 |
| FW port2 · port3 | 192.168.40.1 · 192.168.30.1 |

## Démarrer
1. Importe `topology/FGT-1-Laiterie.zip` (il contient le `.unl`) et démarre tous les appareils.
2. Ouvre la console de FW. Connecte-toi avec `admin`, mot de passe vide, puis choisis ton mot de passe.
3. Colle le contenu de [`configs/a-coller/FW.txt`](configs/a-coller/FW.txt). Les postes sont déjà réglés.
4. Tape `get system interface physical port1` : tu lis l'adresse donnée par ton réseau. Ouvre-la dans ton navigateur.

> **Pour le lab seulement :** la page est ouverte en `http` sur le port de gestion. En entreprise, on garde `https` et on limite l'accès aux administrateurs.

## Constater la panne
Sur TECHNICIEN :
```text
ping 192.168.30.20 -P 6 -p 443 -c 2
```
Résultat : `timeout`.

## Ta mission
Dans **Policy & Objects → Firewall Policy**, trouve pourquoi la règle du technicien ne sert jamais. Répare **sans supprimer de règle**.

??? success "Solution"
    La règle `Bloquer-Production` est placée au-dessus. Le pare-feu lit de haut en bas et s'arrête à la première règle qui correspond.

    Clique sur **By Sequence**, attrape `Technicien-vers-Machine` par le bord gauche et glisse-la au-dessus de `Bloquer-Production`.

    En commande :
    ```text
    config firewall policy
     move 2 before 1
    end
    ```

## Vérifier
- La même commande affiche `Connect 443@192.168.30.20`.
- La colonne **Bytes** de la règle du technicien ne reste plus à 0.
- Avec `-p 23`, la réponse reste `timeout` : seul le service prévu passe.
