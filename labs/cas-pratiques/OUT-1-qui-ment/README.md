# OUT-1 · Le réseau est lent ? Qui ment ?

**Série :** L'enquête · **Niveau :** débutant à CCNA · **Auteur :** Hilaire TCHOUATEU
**À installer :** Wireshark seulement, gratuit sur [wireshark.org](https://www.wireshark.org/). La maquette du réseau est facultative.

<!-- import-lab -->
!!! download "Télécharger le lab"

    [:material-download: La maquette (.zip)](topology/OUT-1-Qui-Ment.zip){ .md-button .md-button--primary }
    [Le fichier .unl seul](topology/OUT-1-Qui-Ment.unl){ .md-button }

    **Les captures :** [sonia-avant.pcap](captures/sonia-avant.pcap) · [serveur-avant.pcap](captures/serveur-avant.pcap) · [sonia-apres.pcap](captures/sonia-apres.pcap) · [serveur-apres.pcap](captures/serveur-apres.pcap)

    La maquette s'importe dans PNETLab. Les images Cisco ne sont pas fournies.
<!-- /import-lab -->

**Le ticket :** « Ouvrir une réservation prend une dizaine de secondes. Le réseau est lent, réparez-le ! »

**Ta mission :** prouver qui fait attendre Sonia. **Rien à configurer :** les captures ont été faites sur de vraies machines, tu mènes l'enquête.

## La topologie

![Topologie](diagrams/topology.png)

| Machine | Adresse | Rôle |
|---|---|---|
| PC-SONIA | 10.70.51.21 | Poste de l'agence de voyages |
| SRV-RESA | 10.70.20.10 | Application de réservation |
| SRV-BASE | 10.70.30.10 | Base de données : 3 millions de réservations |

Le chemin d'une recherche : **Sonia → application → base → application → Sonia.** L'agence rejoint le siège par un **VPN** (Virtual Private Network), un tunnel chiffré à travers Internet.

## 1. Facultatif : tester le réseau
Importe `OUT-1-Qui-Ment.zip` dans PNETLab, démarre tout et attends environ 5 minutes. Tout est déjà configuré. Si un poste reste éteint, démarre-le une seconde fois. Sur PC-SONIA :

```text
ping 10.70.20.10
ping 10.70.30.10
```

Les deux répondent, en une dizaine de millisecondes. Juste après le démarrage, les temps peuvent dépasser 200 ms, ou la passerelle ne pas répondre : attends deux minutes et recommence. Ici, les trois machines sont de simples postes de test : la lenteur se voit dans les captures, pas dans la maquette.

## 2. Première capture : chez Sonia
Ouvre `sonia-avant.pcap` dans Wireshark. Dans la barre de filtre, tape ceci, puis Entrée :

```text
tcp.stream eq 0
```

Tu ne vois plus que la première recherche de Sonia.

1. Repère la ligne `GET /reservation` : c'est la question de Sonia.
2. Regarde la ligne juste en dessous, un `[ACK]` : l'accusé de réception du serveur. Combien de temps après la question arrive-t-il ?
3. Clique sur la ligne `HTTP/1.1 200 OK` avec `(application/json)`. Dans le détail, ouvre **Hypertext Transfer Protocol** et lis **Time since request**.

**Question A :** le réseau est-il lent ?

## 3. Deuxième capture : sur le serveur
Ouvre `serveur-avant.pcap`, et tape ce filtre :

```text
tcp.stream eq 14 and mysql
```

Ce sont les échanges entre l'application et la base pour la même recherche. Compare le temps de la dernière ligne `Request Query` et celui de la ligne `Response TABULAR`, juste après.

**Question B :** qui fait attendre Sonia ?

??? success "Les réponses"
    **A. Le réseau est innocent.** Le serveur accuse réception en **14 ms**, mais sa réponse n'arrive que **11 secondes** après la question.

    **B. La base est coupable.** L'application l'interroge tout de suite, et la base met **10,7 secondes** à répondre.

    **Pourquoi ?** La colonne « référence » n'avait pas d'**index**, l'équivalent de l'index à la fin d'un livre. Pour un seul dossier, la base relisait toute la table. La commande `EXPLAIN` le montre : `type: ALL`, 2 877 117 lignes estimées. Six autres comptoirs cherchaient en même temps, donc chacun attendait encore plus.

    **La réparation,** faite par l'administrateur de la base :

    ```sql
    CREATE INDEX idx_reference ON reservations (reference);
    ```

## 4. La preuve après réparation
Ouvre `sonia-apres.pcap` avec le filtre `tcp.stream eq 0`, et relis **Time since request** : **0,04 seconde**, avec les mêmes six comptoirs et le même réseau.

**À retenir :** un accusé de réception rapide et une réponse tardive accusent le serveur ou ce qu'il y a derrière, pas le réseau. Mesure avant d'accuser.
