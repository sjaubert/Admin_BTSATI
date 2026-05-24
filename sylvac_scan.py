"""
Scan BLE - Détection des comparateurs Sylvac S_Dial Work Smart
Auteur : Stéphane Jaubert / Pôle Formation UIMM CVDL

Prérequis :
    pip install bleak

Usage :
    python sylvac_scan.py

Ce script :
    1. Scanne tous les appareils BLE à portée
    2. Filtre les appareils Sylvac (par nom ou fabricant)
    3. Se connecte à chacun et liste leurs services et caractéristiques
    4. Tente de lire ou de s'abonner aux notifications pour identifier
       la caractéristique qui transmet les mesures
"""

import asyncio
import sys
from bleak import BleakScanner, BleakClient
from bleak.backends.device import BLEDevice

# Mots-clés pour identifier les appareils Sylvac (insensible à la casse)
SYLVAC_KEYWORDS = ["sylvac", "s_dial", "sdial", "sylvac_bt"]

# Durée du scan initial (secondes)
SCAN_DURATION = 10

# Durée de la tentative de notification par caractéristique (secondes)
NOTIF_DURATION = 3


def est_sylvac(device: BLEDevice) -> bool:
    """Retourne True si l'appareil semble être un Sylvac."""
    nom = (device.name or "").lower()
    return any(kw in nom for kw in SYLVAC_KEYWORDS)


def afficher_separateur(titre: str = "") -> None:
    ligne = "=" * 60
    if titre:
        print(f"\n{ligne}")
        print(f"  {titre}")
        print(ligne)
    else:
        print(ligne)


async def scanner_appareils() -> list[BLEDevice]:
    """Scanne les appareils BLE et retourne ceux identifiés comme Sylvac."""
    print(f"\nScan BLE en cours ({SCAN_DURATION}s)...\n")
    appareils = await BleakScanner.discover(timeout=SCAN_DURATION)

    print(f"{len(appareils)} appareil(s) BLE detecte(s) au total.\n")

    sylvac_trouves = [a for a in appareils if est_sylvac(a)]

    if not sylvac_trouves:
        print("Aucun appareil Sylvac detecte automatiquement.")
        print("Liste de tous les appareils trouves (pour identification manuelle) :\n")
        for a in sorted(appareils, key=lambda x: x.name or ""):
            print(f"  [{a.address}]  {a.name or '(sans nom)':30s}  RSSI: {a.rssi} dBm")
        print(
            "\nConseils :"
            "\n  - Verifiez que les comparateurs sont allumes et en mode BLE actif"
            "\n  - Si le nom ne contient pas 'sylvac', ajoutez son adresse MAC dans SYLVAC_KEYWORDS"
            "\n  - Utilisez nRF Connect (Android/iOS) pour confirmer l'adresse MAC"
        )
    else:
        print(f"{len(sylvac_trouves)} appareil(s) Sylvac identifie(s) :\n")
        for a in sylvac_trouves:
            print(f"  [{a.address}]  {a.name}  RSSI: {a.rssi} dBm")

    return sylvac_trouves


async def explorer_appareil(device: BLEDevice) -> None:
    """Se connecte à un appareil et liste ses services, caractéristiques et descripteurs."""
    afficher_separateur(f"Appareil : {device.name}  |  {device.address}")

    try:
        async with BleakClient(device.address, timeout=15.0) as client:
            print(f"  Connecte : {client.is_connected}\n")

            for service in client.services:
                print(f"  SERVICE  {service.uuid}")
                print(f"           {service.description}")

                for carac in service.characteristics:
                    props = ", ".join(carac.properties)
                    print(f"\n    CARACTERISTIQUE  {carac.uuid}")
                    print(f"    Description      : {carac.description}")
                    print(f"    Proprietes       : {props}")

                    # Tentative de lecture
                    if "read" in carac.properties:
                        try:
                            valeur = await client.read_gatt_char(carac.uuid)
                            print(f"    Valeur lue (hex) : {valeur.hex()}")
                            print(f"    Valeur lue (raw) : {list(valeur)}")
                        except Exception as e:
                            print(f"    Lecture echouee  : {e}")

                    # Tentative d'abonnement aux notifications
                    if "notify" in carac.properties or "indicate" in carac.properties:
                        print(f"    --> Notification disponible, test en cours ({NOTIF_DURATION}s)...")
                        notifications_recues = []

                        def handler(sender, data):
                            notifications_recues.append(data)
                            print(f"    NOTIFICATION [{sender}]  hex={data.hex()}  raw={list(data)}")

                        try:
                            await client.start_notify(carac.uuid, handler)
                            await asyncio.sleep(NOTIF_DURATION)
                            await client.stop_notify(carac.uuid)
                            if not notifications_recues:
                                print("    Aucune notification recue pendant le test.")
                        except Exception as e:
                            print(f"    Abonnement echoue : {e}")

                    for desc in carac.descriptors:
                        print(f"      Descripteur : {desc.uuid}  {desc.description}")

                print()

    except Exception as e:
        print(f"  Erreur de connexion a {device.address} : {e}")


async def main() -> None:
    afficher_separateur("Scanner BLE - Sylvac S_Dial Work Smart")
    print("Pôle Formation UIMM CVDL - Stéphane Jaubert")

    appareils = await scanner_appareils()

    if not appareils:
        print(
            "\nRelancez le script en ajoutant manuellement l'adresse MAC dans le code,"
            "\nou apres avoir identifie l'appareil via nRF Connect."
        )
        sys.exit(0)

    print("\n\nExploration détaillée des appareils Sylvac...\n")
    for appareil in appareils:
        await explorer_appareil(appareil)

    afficher_separateur("Scan terminé")
    print(
        "Prochaines etapes :"
        "\n  1. Notez l'UUID de la caracteristique qui emet des notifications"
        "\n  2. Analysez le format hex (generalement : signe + valeur sur 2 octets little-endian)"
        "\n  3. Utilisez cet UUID dans le script de collecte multi-appareils"
    )


if __name__ == "__main__":
    asyncio.run(main())
