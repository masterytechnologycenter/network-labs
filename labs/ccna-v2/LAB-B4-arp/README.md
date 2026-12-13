# LAB B4 · Le PC de l'accueil n'atteint pas Internet

| Bloc | Packet Tracer | EVE-NG / PnetLab | Durée |
|---|---|---|---|
| B · Les bases du réseau (hors programme de l'examen) | ✓ complet | ✗ (lab Packet Tracer seulement) | 20 min |

!!! danger "Le ticket"
    Le nouveau PC de l'accueil imprime et ouvre l'intranet, mais il n'atteint pas le site du fournisseur, sur Internet. Les autres PC, eux, y arrivent.

## Ta mission

1. Sur PC-1, lis l'adresse, le masque et la passerelle (`ipconfig`), puis la table ARP (`arp -a`)
2. En mode Simulation (filtres ARP et ICMP), envoie un ping de PC-1 vers PC-2 : qui reçoit la demande ARP, qui répond ?
3. Envoie un ping de PC-1 vers 203.0.113.10 (Internet) : quelle adresse la demande ARP cherche-t-elle ? Regarde ensuite `show ip arp` sur R1
4. Sur PC-ACCUEIL : l'intranet répond-il ? Et Internet ? Lis ses trois réglages
5. Trouve le réglage faux et corrige-le
6. Valide : PC-ACCUEIL atteint 203.0.113.10

## Vérifie avec

```
ipconfig  ·  arp -a          (PC-ACCUEIL)
ping 203.0.113.10            (PC-ACCUEIL)
show ip arp                  (R1)
```

## Démarrer le lab

Ouvre le fichier `topology/CCNA-LAB-B4.pkt`. Il a été enregistré avec Packet Tracer 9.0.1 : une version plus ancienne peut refuser de l'ouvrir.

## Solution (formateur)

PC-ACCUEIL a pour passerelle **192.168.1.254**, une adresse qui n'existe pas dans l'agence. Le technicien a recopié la fiche d'adressage d'une autre agence, où la passerelle est la box. Le réseau local marche, parce qu'il n'a pas besoin de passerelle. Vers Internet, la demande ARP « qui a 192.168.1.254 ? » reste sans réponse.
Correction : PC-ACCUEIL → IP Configuration → Default Gateway **192.168.1.1** (R1). Le ping vers 203.0.113.10 réussit, et `arp -a` montre 192.168.1.1 avec l'adresse MAC de R1.
Bonne pratique : une fiche d'adressage à jour pour chaque site ; en entreprise, l'adressage automatique par DHCP (vidéo 1.7).
