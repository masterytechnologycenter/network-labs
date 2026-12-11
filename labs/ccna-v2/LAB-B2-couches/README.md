# LAB B2 · Le serveur répond au ping, mais l'intranet ne s'ouvre pas

| Bloc | Packet Tracer | EVE-NG / PnetLab | Durée |
|---|---|---|---|
| B · Les bases du réseau (hors programme de l'examen) | ✓ complet | ✗ (lab Packet Tracer seulement) | 15 min |

!!! danger "Le ticket"
    Depuis ce matin, l'intranet de l'agence ne s'ouvre plus. Pourtant, le serveur répond au ping.

## Ta mission

1. Vérifie le symptôme : sur PC-1, ouvre le navigateur (Desktop → Web Browser) et demande http://192.168.1.50
2. Monte couche par couche : regarde les voyants des câbles, puis, depuis PC-1, envoie un ping au serveur SRV-INTRANET
3. Passe en mode Simulation, garde seulement les filtres HTTP et TCP (Edit Filters → onglet Misc), relance la demande du navigateur et suis les messages
4. Ouvre la réponse du serveur (onglet OSI Model, puis les détails du message) : jusqu'à quelle couche monte-t-elle ? Quels drapeaux TCP vois-tu ?
5. Trouve ce qui manque sur le serveur et corrige, sans taper aucune commande
6. Valide : la demande HTTP part, et la page de l'intranet s'ouvre

## Vérifie avec

```
ping 192.168.1.50          (invite de commandes de PC-1)
http://192.168.1.50        (navigateur de PC-1)
```

## Démarrer le lab

Ouvre le fichier `topology/CCNA-LAB-B2.pkt`. Il a été enregistré avec Packet Tracer 9.0.1 : une version plus ancienne peut refuser de l'ouvrir.

## Solution (formateur)

Le serveur répond au ping : les couches 1 à 3 fonctionnent. Mais en mode Simulation, la réponse du serveur ne monte que jusqu'à la couche 4 et porte les drapeaux ACK et RST : la connexion TCP vers le port 80 est refusée, parce qu'aucun programme n'y écoute. Sur SRV-INTRANET, onglet Services → HTTP, le service HTTP est sur Off : le prestataire l'a arrêté pendant une mise à jour, hier soir, et a oublié de le relancer.
Correction : SRV-INTRANET → Services → HTTP → **On**. La demande HTTP part, et la page « Intranet de l'agence » s'ouvre.
Bonne pratique : après une maintenance, vérifier le service lui-même (la page s'ouvre), pas seulement le ping.
