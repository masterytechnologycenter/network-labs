# LAB 1.5 · Le portable voit le SSID mais ne se connecte pas

| Objectif CCNA v2 | Packet Tracer | EVE-NG / PnetLab | Durée |
|---|---|---|---|
| 1.5 | ✓ complet (contrôleur WLC-2504, borne légère 3702i, portable WPC300N) | ✗ impossible (pas de radio Wi-Fi émulée) | 5 min |

!!! danger "Le ticket"
    Nouvelle clé Wi-Fi depuis lundi. Le portable de la comptable voit « MTC-STAFF », mais ne se connecte plus.

## Ta mission

1. Sur le portable, Desktop > PC Wireless > Connect : le réseau MTC-STAFF est-il visible ?
2. `ipconfig` : le portable a-t-il une adresse du réseau 192.168.30 ? Des ondes le relient-elles à la borne sur le schéma ?
3. Compare les réglages Wi-Fi du portable (Config > Wireless0) et ceux du réseau sur le contrôleur (PC-ADMIN > Web Browser > 192.168.30.2 > WLANs > Security)
4. Corrige, puis valide : ondes sur le schéma, adresse DHCP en 192.168.30, ping de la passerelle

## Vérifie avec

```
Portable : Desktop > PC Wireless > Connect      Config > Wireless0
WLC : WLANs > MTC-STAFF > Security
ipconfig
ping 192.168.30.1
```

## Démarrer le lab

- **Packet Tracer** : ouvre `topology/CCNA-LAB-1.5.pkt` (enregistré avec Packet Tracer 9.0.1 : une version plus ancienne peut refuser de l'ouvrir).
- Configurations : `configs/initial/` (départ, avec la panne) et `configs/final/` (corrigées).

## Solution

??? success "Afficher la solution"
    **Cause.** Le réseau MTC-STAFF du contrôleur attend WPA2-PSK (AES) avec la clé MasteryWifi2026 ; le portable a encore l’ancienne clé MasteryWifi2025.

    ```
    Portable > Config > Wireless0 : SSID MTC-STAFF, WPA2-PSK, AES, clé MasteryWifi2026
    ```

    **À retenir.** Voir le nom du réseau ne suffit pas : compare toujours le SSID, le mode de sécurité et la clé.
