# LAB B5 · L'audit signale le port 23 de R1

| Bloc | Packet Tracer | EVE-NG / PnetLab | Durée |
|---|---|---|---|
| B · Les bases du réseau (hors programme de l'examen) | ✓ complet | ✗ (lab Packet Tracer seulement) | 25 min |

!!! danger "Le ticket"
    Audit de sécurité de l'agence : le routeur R1 accepte encore les connexions Telnet, sur le port 23. Les identifiants y circulent en clair. À fermer : seul SSH doit être accepté.

## Ta mission

1. Sur PC-2, ouvre http://intranet.agence.internal dans le navigateur
2. En mode Simulation, rejoue la demande : repère la question DNS (UDP, port 53), puis les 3 temps de la connexion TCP (SYN, SYN+ACK, ACK), puis la demande HTTP
3. Prouve ce que dit l'audit : depuis PC-2, `telnet 192.168.1.1` (compte `admin`, mot de passe `Agence!2026`), puis sur R1 `show tcp brief`
4. Ferme le port 23 sur les lignes VTY de R1 : seul SSH doit être accepté
5. Valide : Telnet est refusé, SSH (`ssh -l admin 192.168.1.1`) est accepté. Regarde de nouveau `show tcp brief` pendant la session SSH

Les identifiants `admin` / `Agence!2026` sont ceux du lab, et seulement du lab.

## Vérifie avec

```
show tcp brief               (R1)
telnet 192.168.1.1           (PC-2)
ssh -l admin 192.168.1.1     (PC-2)
```

## Démarrer le lab

Ouvre le fichier `topology/CCNA-LAB-B5.pkt`. Il a été enregistré avec Packet Tracer 9.0.1 : une version plus ancienne peut refuser de l'ouvrir.

## Solution (formateur)

Les lignes VTY de R1 n'acceptent que Telnet (`transport input telnet`). Le prestataire a fait ses premiers réglages en Telnet, a préparé SSH ensuite (clés RSA, version 2), mais n'a jamais basculé les lignes. Rien ne tombe en panne : seul un audit le voit.
Correction : `line vty 0 4`, puis `transport input ssh`. Telnet est alors refusé, et pendant une session SSH, `show tcp brief` montre 192.168.1.1.22 ESTABLISHED.
Bonne pratique : limiter aussi qui peut se connecter aux lignes VTY (`access-class`, vidéo 4.6) et éteindre les services inutiles.
