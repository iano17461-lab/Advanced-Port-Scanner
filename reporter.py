import json
import os
from datetime import datetime
from colorama import Fore, Style


def save_report(host, open_ports, banners, filename=None):
    """
    Salva i risultati della scansione in un file JSON nella cartella reports/.

    Il nome del file include host, data e ora con i secondi per evitare
    sovrascritture in caso di scansioni multiple nello stesso minuto.

    Crea automaticamente la cartella reports/ se non esiste.
    Gestisce errori di permessi e disco pieno senza crash.

    Restituisce il percorso del file salvato, o None in caso di errore.
    """
    if not filename:
        # Includiamo i secondi (%S) per evitare sovrascritture
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        # Puliamo il nome host da caratteri non validi nei path
        safe_host = host.replace(".", "_").replace(":", "_")
        filename = f"reports/scan_{safe_host}_{timestamp}.json"

    # Creiamo la cartella reports/ se non esiste ancora
    output_dir = os.path.dirname(filename)
    if output_dir:
        os.makedirs(output_dir, exist_ok=True)

    report = {
        "target": host,
        "scan_date": datetime.now().isoformat(),
        "total_open_ports": len(open_ports),
        "open_ports": open_ports,
        "port_details": {str(p): banners.get(p, "unknown") for p in open_ports}
    }

    try:
        with open(filename, 'w', encoding='utf-8') as f:
            json.dump(report, f, indent=4, ensure_ascii=False)
        print(f"\n  {Fore.GREEN}[+]{Style.RESET_ALL} Report salvato: {filename}")
        return filename
    except PermissionError:
        print(f"\n  {Fore.RED}[!] Permesso negato: impossibile scrivere in '{filename}'.{Style.RESET_ALL}")
        return None
    except OSError as e:
        print(f"\n  {Fore.RED}[!] Errore durante il salvataggio del report: {e}{Style.RESET_ALL}")
        return None
