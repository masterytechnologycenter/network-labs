# LAB A1-A2 · Un nouveau poste, aucun ping

| Formation | Objectif CCNA v2.0 | Plateforme | Durée |
|---|---|---|---|
| Formation CCNA v2.0 · leçons A1 et A2 (préparer son labo) | 1.3 Adresses IPv4 et masques | Packet Tracer ou EVE-NG / PnetLab | 5 min |

Le lab des vidéos **A1** et **A2** de la formation CCNA v2.0 : on prépare son labo, puis on le teste sur une vraie panne.

![Topologie](diagrams/topology.png)

!!! danger "Le ticket"
    PC2 vient d'être installé : il ne joint ni PC1, ni la passerelle. PC1, lui, fonctionne. Le câble a été testé.

## Ta mission

1. Relève l'adresse, le masque et la passerelle de chaque PC
2. Calcule le réseau de chacun avec la méthode du pas
3. Explique pourquoi PC2 ne joint pas sa passerelle
4. Corrige PC2, sans toucher au routeur
5. Valide : ping de la passerelle et de PC1

## Vérifie avec

```
ipconfig /all          (PC Packet Tracer)
show ip                (VPCS sous EVE-NG)
ping 192.168.10.1
```

## Démarrer le lab

- **Packet Tracer** : [télécharge le fichier .pkt](topology/CCNA-LAB-1.3.pkt). Il contient la panne.
- **PnetLab / EVE-NG** : importe [le kit .zip](topology/CCNA-LAB-1-3-Masque.zip) (ou directement [le fichier .unl](topology/CCNA-LAB-1-3-Masque.unl)). Les PC sont des VPCS ; les configurations de départ, avec la panne, se chargent au démarrage.
- Configurations : `configs/initial/` (départ, avec la panne) et `configs/final/` (corrigées).

## Solution

??? success "Afficher la solution"
    **Cause.** PC2 a un masque /25 : avec 192.168.10.130/25, il se croit dans le réseau 192.168.10.128. Le technicien a donc pris comme passerelle la 1re adresse de ce petit réseau, 192.168.10.129, qui n'existe pas : le routeur est en 192.168.10.1. PC2 envoie tout vers cette passerelle fantôme, y compris le trafic vers PC1 (.10), qu'il croit hors de son réseau.

    ```
    PC2 : adresse 192.168.10.130, masque 255.255.255.0, passerelle 192.168.10.1
    ```

    **À retenir.** Un masque faux entraîne une passerelle fausse : le poste ne joint plus personne. On corrige le masque, puis la passerelle.
