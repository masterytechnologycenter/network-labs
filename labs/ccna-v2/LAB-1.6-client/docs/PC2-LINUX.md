# CCNA-LAB-1.6 · Régler PC2 (Ubuntu 22.04) sous EVE-NG / PnetLab

PC2 est un vrai poste Linux : l'image `linux-ubuntu-22.04-server`. EVE-NG ne lui charge pas de configuration au démarrage : on la tape dans sa console.

**La console de PC2 est en VNC :** pas de copier-coller, et le clavier y est en QWERTY. Connecte-toi avec le compte `root` de l'image.

## Les commandes de départ

| N° | À taper | Rôle |
|---|---|---|
| 1 | `loqdkeys fr` (c'est `loadkeys fr` tapé sur un clavier AZERTY) | Clavier en AZERTY |
| 2 | `ip -br link` | Repère le nom de la carte reliée à SW1 (en général `ens3`) |
| 3 | `ip link set ens3 up` | Carte allumée |
| 4 | `ip addr add 192.168.10.22/24 dev ens3` | Adresse et masque |
| 5 | `ip route add default via 192.168.10.1` | Passerelle (la bonne) |
| 6 | `rm -f /etc/resolv.conf` | Retire le lien vers le DNS local d'Ubuntu |
| 7 | `echo "nameserver 192.168.10.35" > /etc/resolv.conf` | Serveur DNS du poste (réglage de départ du lab) |

Vérifie : `ip -br addr` montre **une seule** adresse sur `ens3`, 192.168.10.22/24. Si une 2e adresse en 192.168.10 apparaît (DHCP automatique de l'image), tape `ip addr flush dev ens3`, puis refais les lignes 4 et 5.

Ces réglages ne survivent pas à un « Wipe » du nœud : refais les lignes 1 à 7 après un Wipe.
