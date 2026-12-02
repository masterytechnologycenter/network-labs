# PT-TP04 · Le site intranet ne s'ouvre pas… mais le ping marche

| Parcours | Niveau | Objectif CCNA v2 | Plateforme | Durée |
|---|---|---|---|---|
| TP Packet Tracer | Débutant | 1.6 Dépanner les paramètres IP d'un poste client · 1.7 DHCP | Cisco Packet Tracer | 10 à 15 min |

Le TP de la vidéo **Ton premier jour d'admin · ticket #3**. On reprend le réseau de [PT-TP03](../PT-TP03-port-desactive/README.md), réparé : les trois PC de l'accueil reçoivent leur adresse par le DHCP. Server0 sert maintenant aussi le **DNS** et le **site intranet** `http://intranet.mastery.lab`.

> **TICKET #3** · Le site intranet ne s'ouvre pas sur les PC de l'accueil. Pourtant, le ping vers le serveur marche. À toi de jouer.

**[Télécharger le fichier Packet Tracer (.pkt)](topology/PT-TP04-panne.pkt)**

Ce fichier contient **la panne** : tu peux la résoudre toi-même. Il a été enregistré avec Packet Tracer 9.0.1 : une version plus ancienne peut refuser de l'ouvrir. Dans ce cas, construis le réseau toi-même avec les tableaux ci-dessous.

## Topologie

![Topologie PT-TP04](diagrams/topology.png)

```
 PC0 ───────┐                                       ┌─ Server0 (DHCP, DNS, site intranet)
 PC1 ───────┼─ Switch0 ─ Gi0/0 [Router0] Gi0/1 ─ Switch1
 Stagiaire ─┘
        ACCUEIL 192.168.10.0/24      SERVEURS 192.168.20.0/24
```

| Appareil | Modèle Packet Tracer | Port | Adresse | Passerelle |
|---|---|---|---|---|
| Router0 | 2911 | Gi0/0 (vers Switch0 Gi0/1) | 192.168.10.1/24, `ip helper-address 192.168.20.10` | — |
| Router0 | 2911 | Gi0/1 (vers Switch1 Gi0/1) | 192.168.20.1/24 | — |
| PC0 | PC-PT | Fa0 → Switch0 Fa0/1 | DHCP | donnée par le DHCP |
| PC1 | PC-PT | Fa0 → Switch0 Fa0/2 | DHCP | donnée par le DHCP |
| Stagiaire | PC-PT | Fa0 → Switch0 Fa0/4 | DHCP | donnée par le DHCP |
| Server0 | Server-PT | Fa0 → Switch1 Fa0/1 | 192.168.20.10/24 | 192.168.20.1 |

**Server0 → Services :**
- **DHCP** (service **On**) : pool `BUREAU`, passerelle `192.168.10.1`, serveur DNS **tel que dans le fichier**, première adresse `192.168.10.100`, masque `255.255.255.0`, 50 adresses au maximum ;
- **DNS** (service **On**) : `intranet.mastery.lab`, A Record, `192.168.20.10` ;
- **HTTP** : **On** (réglage d'usine).

## Ta mission

1. **Ouvre le `.pkt`.** **PC0** → Desktop → **Web Browser** : tape `http://intranet.mastery.lab`, puis **Go**. Patiente : la réponse peut mettre près d'une minute.
2. **PC0** → **Command Prompt** : `ping 192.168.20.10`, puis `ping intranet.mastery.lab`. Que remarques-tu ?
3. **Où est le problème ?** Le réseau va-t-il bien ? Qu'est-ce qui ne marche qu'avec le nom ?

??? tip "Indice"
    Pour passer d'un nom à une adresse, le PC interroge un serveur DNS. Lequel ? `ipconfig /all` te le dit, à la ligne **DNS Servers**. Compare avec l'adresse du vrai serveur DNS… puis demande-toi qui a donné cette adresse au PC.

## Solution

??? success "Afficher la solution"
    **Ce qu'on voit :**
    - le navigateur répond `Host Name Unresolved` ;
    - `ping 192.168.20.10` : 4 réponses sur 4 (`Received = 4`) : le réseau fonctionne ;
    - `ping intranet.mastery.lab` : `Ping request could not find host intranet.mastery.lab. Please check the name and try again.`
    - `ipconfig /all` : `DNS Servers . . . : 192.168.20.99`. À cette adresse, il n'y a **aucun serveur**.

    **La cause :** le pool DHCP `BUREAU` de Server0 distribue le mauvais serveur DNS, `192.168.20.99`. Le vrai serveur DNS, Server0, connaît bien le nom (`intranet.mastery.lab` → `192.168.20.10`), mais personne ne le lui demande.

    **La correction :**
    1. **Server0** → Services → **DHCP** : clique sur la ligne **BUREAU**, remplace DNS Server par `192.168.20.10`, puis **Save**. Le tableau affiche maintenant 192.168.20.10 dans la colonne DNS Server.
    2. **PC0** → IP Configuration : **Static**, puis **DHCP** : `DHCP request successful.`, DNS Server **192.168.20.10**. Fais de même sur PC1 et sur le Stagiaire.

    **Ce que tu dois voir après la correction :** dans le navigateur de PC0, `http://intranet.mastery.lab` → **Go** : la page du site (« Cisco Packet Tracer ») s'affiche. Vérifie bien l'adresse tapée : un `/` à la place d'un `.` donne aussi `Host Name Unresolved`.

## Pour aller plus loin

Remets la panne, puis donne à PC1 une adresse fixe avec le bon DNS (`192.168.20.10`) : son navigateur ouvre le site, ceux des PC en DHCP non. C'est la preuve que le problème venait du DHCP, et pas du serveur DNS.

**Sources :** RFC 2132, § 3.8 *Domain Name Server Option* (le DHCP donne au poste l'adresse du serveur DNS) ; RFC 1034, *Domain Names – Concepts and Facilities*.
