# LAB B3 · Une adresse MAC inconnue sur le réseau de l'agence

| Bloc | Packet Tracer | EVE-NG / PnetLab | Durée |
|---|---|---|---|
| B · Les bases du réseau (hors programme de l'examen) | ✓ complet | ✗ (lab Packet Tracer seulement) | 20 min |

!!! danger "Le ticket"
    L'outil de supervision a vu passer sur le réseau de l'agence une adresse MAC qui n'est dans aucun inventaire. Où cet appareil est-il branché ?

## Ta mission

1. Sur PC-1, lis ta propre adresse MAC : `ipconfig /all`, ligne Physical Address
2. Sur SW1, vide la table MAC, puis regarde-la : `clear mac address-table dynamic`, puis `show mac address-table`
3. En mode Simulation (filtres ARP et ICMP), envoie un ping de PC-1 vers PC-2 : vers quels ports part la demande ARP ? Et la réponse ?
4. Ouvre la trame ICMP (Outbound PDU Details) et repère chaque case de la trame Ethernet
5. Fais parler l'appareil inconnu (INCONNU → `ping 192.168.1.1`), puis trouve sur SW1 le port où il est branché
6. Corrige comme en entreprise : décris le port, coupe-le, puis vérifie que le reste de l'agence marche toujours

## Vérifie avec

```
show mac address-table        (SW1)
show ip interface brief       (SW1)
ping 192.168.1.50             (PC-1)
```

## Démarrer le lab

Ouvre le fichier `topology/CCNA-LAB-B3.pkt`. Il a été enregistré avec Packet Tracer 9.0.1 : une version plus ancienne peut refuser de l'ouvrir.

## Solution (formateur)

Après le ping d'INCONNU, `show mac address-table` montre une adresse de plus, apprise sur le port **Fa0/9** : la prise murale de la salle de réunion. Ce port était resté actif alors que personne ne s'en sert, et un visiteur y a branché son portable.
Correction sur SW1 : `interface fa0/9`, `description PRISE SALLE REUNION - DESACTIVEE`, `shutdown`. `show ip interface brief` affiche alors Fa0/9 en *administratively down*.
Bonne pratique : couper et décrire les ports inutilisés dès l'installation. La sécurité des ports (vidéo 4.7) automatise cette protection.
