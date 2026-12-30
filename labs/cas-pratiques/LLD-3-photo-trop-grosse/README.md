# LLD-3 · Trop gros ! Les mails passent, pas la photo

**Série :** L'erreur est dans le plan · **Niveau :** CCNA et plus · **Auteur :** Hilaire TCHOUATEU
**Équipements :** routeurs Cisco IOSv

<!-- import-lab -->
!!! download "Importer ce lab dans PNETLab"

    [:material-download: Télécharger le .zip](topology/LLD-3-Photo-Trop-Grosse.zip){ .md-button .md-button--primary }
    [Le fichier .unl seul](topology/LLD-3-Photo-Trop-Grosse.unl){ .md-button }

    Importe le `.zip` ou le `.unl`. Les images Cisco ne sont pas fournies.
<!-- /import-lab -->

**Le ticket :** « Ici la boutique. Les mails du siège arrivent, mais la photo du nouveau flacon charge sans jamais finir. Internet marche. »

**Ta mission :** le gros fichier doit arriver à la boutique, à travers le tunnel chiffré.

## La topologie

![Topologie](diagrams/topology.png)

| Équipement | Rôle |
|---|---|
| SRV-PHOTOS | Le serveur du siège, 10.10.40.20/24 |
| FW-PARFUM | Le pare-feu du siège (ici, un routeur avec des règles de filtrage) |
| RTR-SIEGE, RTR-BOUT | Les deux bouts du tunnel chiffré, Tunnel10 |
| INTERNET | L'opérateur, entre les deux sites |
| PC-BOUT | Le poste de la boutique, 10.20.10.11/24 |

Le serveur et le poste de la boutique sont simulés par des routeurs Cisco. Les cœurs et les étages du plan de la vidéo ne sont pas dans le lab : ils ne jouent aucun rôle dans la panne.

**MTU** (Maximum Transmission Unit) : la taille maximale d'un paquet sur un lien, ici 1500 octets.

## 1. Importer et démarrer
Importe `LLD-3-Photo-Trop-Grosse.zip` dans PNETLab, démarre tous les équipements et attends environ 5 minutes.

## 2. Constater la panne
Sur SRV-PHOTOS, un petit ping puis un gros :

```text
enable
ping 10.20.10.11 size 100
ping 10.20.10.11 size 1500 df-bit
```

`df-bit` interdit de découper le paquet en route. Le petit répond (`!!!!!`), le gros non (`.....`). Le tout premier essai peut perdre une réponse : relance-le.

Fabrique ensuite un gros fichier sur SRV-PHOTOS (quelques dizaines de secondes) :

```text
show tech-support | redirect flash0:photo.txt
dir flash0: | include photo
```

Sur PC-BOUT, demande ce fichier :

```text
enable
copy http://photo:Photo123@10.10.40.20/photo.txt null:
```

Après une longue attente, la copie échoue : `%Error opening ... (I/O error)`.

## 3. Chercher la cause
Sur FW-PARFUM :

```text
enable
show access-lists
```

Le compteur de la dernière ligne, `deny icmp any any`, augmente à chaque gros ping. Quel message est bloqué, et qui l'envoie ? Cherche avant de lire la suite.

??? success "Solution"
    Le tunnel ajoute son emballage : un paquet plein de 1500 octets ne rentre plus. RTR-SIEGE le jette et prévient le serveur avec un message ICMP « trop gros ». FW-PARFUM bloque ce message. Le serveur ne sait rien, et recommence pour rien.

    **Première réparation, sur RTR-SIEGE et sur RTR-BOUT :**

    ```text
    enable
    configure terminal
    interface Tunnel10
     ip mtu 1400
     ip tcp adjust-mss 1360
    end
    write memory
    ```

    - `ip mtu 1400` garde assez de place pour l'emballage du tunnel (GRE et IPsec).
    - `ip tcp adjust-mss 1360` demande aux deux machines de couper plus petit dès le départ : 1400 moins 40 octets d'en-têtes IP et TCP.

    **Deuxième réparation, sur FW-PARFUM :** laisser passer le message, avant la ligne qui bloque.

    ```text
    enable
    configure terminal
    ip access-list extended DEPUIS-LE-TUNNEL
     45 permit icmp any any packet-too-big
    end
    write memory
    ```

    Relance la copie sur PC-BOUT : `319347 bytes copied`. La taille de ton fichier peut être un peu différente.

    **À savoir :** le ping de 1500 octets avec `df-bit` échoue toujours, et c'est normal, car il reste trop gros. Mais le serveur affiche maintenant `M` : il a reçu le message « trop gros ». Un ping de 1400 passe :

    ```text
    ping 10.20.10.11 size 1400 df-bit
    ```

    **Pour aller plus loin :** enlève `ip tcp adjust-mss` des deux tunnels et relance la copie. Elle marche encore, grâce au message que le pare-feu laisse passer. Chaque réparation suffit seule pour ce fichier. Les deux ensemble protègent mieux.
