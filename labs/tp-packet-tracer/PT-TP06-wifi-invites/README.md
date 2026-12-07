# PT-TP06 · Les invités du Wi-Fi voient nos dossiers

| Parcours | Niveau | Objectif CCNA v2 | Plateforme | Durée |
|---|---|---|---|---|
| TP Packet Tracer | Débutant | 2.2 Les ports d'accès (dont la borne Wi-Fi) | Cisco Packet Tracer | 15 à 20 min |

Le TP de la vidéo **Ton premier jour d'admin · ticket #5**. On reprend le réseau de [PT-TP05](../PT-TP05-conflit-imprimante/README.md), réparé, et on le découpe **comme en entreprise : un VLAN par usage**. Le VLAN 10 est celui du personnel, et le VLAN 30 celui des invités, avec une liste d'accès sur le routeur qui leur interdit les réseaux de l'entreprise. On y ajoute la **borne Wi-Fi des invités**, sur Switch0 Fa0/6.

> **TICKET #5** · Un visiteur, connecté au Wi-Fi invités, a vu l'imprimante et les PC du bureau. Ça ne devrait pas être possible. À toi de jouer.

**[Télécharger le fichier Packet Tracer (.pkt)](topology/PT-TP06-panne.pkt)**

Ce fichier contient **la panne** : tu peux la résoudre toi-même. Il a été enregistré avec Packet Tracer 9.0.1 : une version plus ancienne peut refuser de l'ouvrir. Dans ce cas, construis le réseau toi-même avec les tableaux ci-dessous.

Le réseau est simplifié : une borne pour les invités seulement. En entreprise, une seule borne diffuse souvent plusieurs réseaux Wi-Fi, chacun relié à son VLAN.

## Topologie

![Topologie PT-TP06](diagrams/topology.png)

```
 PC0 ─────────┐                                         ┌─ Server0 (DHCP, DNS, site intranet)
 PC1 ─────────┤
 Stagiaire ───┼─ Switch0 ═ trunk ═ Gi0/0 [Router0] Gi0/1 ─ Switch1
 Printer0 ────┤  (Fa0/5)          .10 et .30
 Borne-WiFi ──┘  (Fa0/6) ~~~ Invite (portable en Wi-Fi)
   VLAN 10 PERSONNEL 192.168.10.0/24     SERVEURS 192.168.20.0/24
   VLAN 30 INVITES   192.168.30.0/24
```

| Appareil | Modèle Packet Tracer | Port | Adresse | VLAN |
|---|---|---|---|---|
| Router0 | 2911 | Gi0/0.10 (sous-interface, trunk vers Switch0 Gi0/1) | 192.168.10.1/24, `ip helper-address 192.168.20.10` | 10 |
| Router0 | 2911 | Gi0/0.30 (sous-interface) | 192.168.30.1/24, `ip helper-address 192.168.20.10`, `ip access-group INVITES in` | 30 |
| Router0 | 2911 | Gi0/1 (vers Switch1 Gi0/1) | 192.168.20.1/24 | — |
| PC0, PC1, Stagiaire | PC-PT | Fa0 → Switch0 Fa0/1, Fa0/2, Fa0/4 | DHCP | 10 |
| Printer0 | Printer-PT | Fa0 → Switch0 Fa0/5 | 192.168.10.50/24 (fixe) | 10 |
| **Borne-WiFi** | AccessPoint-PT | Port 0 → Switch0 **Fa0/6** (description « BORNE WIFI INVITES ») | — | **tel que dans le fichier** |
| Invite | Laptop-PT (carte Wi-Fi WPC300N) | Wi-Fi vers Borne-WiFi | DHCP | — |
| Server0 | Server-PT | Fa0 → Switch1 Fa0/1 | 192.168.20.10/24 | — |

**Liste d'accès INVITES** (Router0, en entrée sur Gi0/0.30) :
```
ip access-list extended INVITES
 permit udp any any eq bootps
 deny ip any 192.168.10.0 0.0.0.255
 deny ip any 192.168.20.0 0.0.0.255
 permit ip any any
```
La ligne 10 laisse passer la demande d'adresse (DHCP) vers le serveur. Les lignes 20 et 30 interdisent le réseau du personnel et celui des serveurs. La ligne 40 laisse tout le reste, donc Internet.

**Server0 → Services :** DHCP avec deux plages. `BUREAU` : passerelle `192.168.10.1`, DNS `192.168.20.10`, à partir de `192.168.10.100`. `INVITES` : passerelle `192.168.30.1`, DNS public `8.8.8.8`, à partir de `192.168.30.100`. Le DNS (`intranet.mastery.lab` → `192.168.20.10`) est le même qu'à la fin de PT-TP05.

## Ta mission

1. **Ouvre le `.pkt`.** **Invite** → Desktop → **IP Configuration** : quelle adresse a reçu le portable de l'invité ? À quel réseau appartient-elle ?
2. Toujours sur Invite, **Command Prompt** : `ping 192.168.10.50` (l'imprimante), puis `ping 192.168.20.10` (le serveur). Répondent-ils ?
3. Sur **Router0** : `show ip interface brief`, puis `show access-lists`. La liste d'accès des invités existe-t-elle ?
4. Sur **Switch0** : `show vlan brief`. **Dans quel VLAN est le port de la borne ?**

??? tip "Indice"
    La liste d'accès ne protège que ce qui arrive par la sous-interface Gi0/0.30, celle du VLAN 30. Si la borne n'est pas dans le VLAN 30, ses invités n'y passent jamais…

## Solution

??? success "Afficher la solution"
    **Ce qu'on voit :**
    - Invite : `192.168.10.103`, passerelle `192.168.10.1`, DNS `192.168.20.10` : une adresse du **VLAN 10 du personnel** ;
    - `ping 192.168.10.50` : 4 réponses sur 4 ; `ping 192.168.20.10` : 4 réponses sur 4 ;
    - Router0 : `GigabitEthernet0/0.30` en `192.168.30.1`, up/up ; la liste `INVITES` est bien là, avec ses 4 lignes ;
    - Switch0, `show vlan brief` : le VLAN 10 PERSONNEL contient Fa0/1, Fa0/2, Fa0/4, Fa0/5 **et Fa0/6** ; le VLAN 30 INVITES n'a **aucun port**.

    **La cause :** à l'installation, le prestataire a copié la configuration du port voisin. Le port de la borne, **Fa0/6**, est resté dans le **VLAN 10** du personnel. L'invité reçoit donc une adresse du bureau, passe par la sous-interface du personnel, et la liste d'accès des invités ne s'applique jamais à lui.

    **La correction :** sur Switch0, en mode configuration :
    ```
    interface fastEthernet 0/6
     switchport access vlan 30
    end
    show vlan brief
    copy running-config startup-config
    ```
    `show vlan brief` affiche maintenant **30 INVITES Fa0/6**.

    **Ce que tu dois voir après la correction :** sur Invite → IP Configuration, coche **Static** puis de nouveau **DHCP** :
    - `DHCP request successful.`, adresse `192.168.30.100`, passerelle `192.168.30.1`, DNS `8.8.8.8` ;
    - `ping 192.168.10.50` : `Reply from 192.168.30.1: Destination host unreachable.` ×4. C'est le routeur qui répond, et il refuse : la liste d'accès fait son travail ;
    - `ping 192.168.30.1` : 4 réponses sur 4. L'invité garde sa passerelle, donc Internet.

    **La règle à retenir :** chaque port d'accès est mis dans le VLAN de **l'usage** de l'appareil branché (personnel, invités, téléphonie…). On vérifie avec `show vlan brief` après chaque installation, et on décrit chaque port (`description`) pour qu'on ne le recopie pas par erreur.

## Pour aller plus loin

Remets la panne et passe en mode **Simulation** : lance le ping de l'invité vers l'imprimante et regarde par quelle sous-interface du routeur passe le paquet, Gi0/0.10 ou Gi0/0.30.

**Sources :** Cisco, *VLAN Configuration Guide* (Catalyst 2960) ; aide de Packet Tracer 9.0.1 (commandes du 2960 et du 2911) ; enregistrement du TP par l'auteur (06/12/2026).
