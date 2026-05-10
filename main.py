import sys
import argparse
from utils import print_banner
from scanner import scan_range
from reporter import save_report


def parse_ports(ports_str):
    """
    Converte la stringa delle porte in start e end.

    Accetta due formati:
      - Range:  '1-1000'   → start=1,   end=1000
      - Lista:  '22,80,443' → start=22, end=443
      - Singola: '443'     → start=443, end=443

    Restituisce (start, end) come interi.
    Lancia ValueError se il formato non e riconosciuto.
    """
    ports_str = ports_str.strip()

    if "-" in ports_str:
        parts = ports_str.split("-")
        if len(parts) != 2:
            raise ValueError(f"Formato range non valido: '{ports_str}'. Usa es. '1-1000'")
        return int(parts[0]), int(parts[1])

    elif "," in ports_str:
        ports = list(map(int, ports_str.split(",")))
        return min(ports), max(ports)

    else:
        # Porta singola
        port = int(ports_str)
        return port, port


def main():
    """
    Punto di ingresso del programma.

    Gestisce gli argomenti CLI, avvia la scansione e salva il report.
    Gli errori critici vengono intercettati e mostrati con messaggi chiari.
    """
    print_banner()

    parser = argparse.ArgumentParser(
        description="Advanced Port Scanner — Portfolio Project",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Esempi:
  python main.py scanme.nmap.org
  python main.py scanme.nmap.org -p 1-1000
  python main.py 192.168.1.1 -p 22,80,443
  python main.py 10.0.0.5 -p 1-500 -t 100
        """
    )
    parser.add_argument(
        "target",
        help="IP o hostname da scansionare (es. scanme.nmap.org)"
    )
    parser.add_argument(
        "-p", "--ports",
        type=str,
        default="1-1000",
        help="Range di porte (es. 1-1000 o 22,80,443 o 443). Default: 1-1000"
    )
    parser.add_argument(
        "-t", "--threads",
        type=int,
        default=50,
        help="Numero massimo di thread per la scansione (default: 50)"
    )

    args = parser.parse_args()

    # Validazione e parsing del range porte
    try:
        start, end = parse_ports(args.ports)
    except ValueError as e:
        print(f"\n  [!] Errore nel formato porte: {e}")
        sys.exit(1)

    if start < 1 or end > 65535 or start > end:
        print(f"\n  [!] Range porte non valido: {start}-{end}. "
              f"Le porte valide sono tra 1 e 65535.")
        sys.exit(1)

    # Avvio scansione
    try:
        open_ports, banners = scan_range(args.target, start, end, args.threads)
    except KeyboardInterrupt:
        print(f"\n\n  [~] Scansione interrotta. Arrivederci!")
        sys.exit(0)

    # Riepilogo risultati
    print(f"\n  === RISULTATI SCANSIONE ===")
    print(f"  Host:               {args.target}")
    print(f"  Range scansionato:  {start}-{end}")
    print(f"  Porte aperte:       {len(open_ports)}")

    if open_ports:
        print()
        for port in open_ports:
            banner = banners.get(port, "unknown")
            print(f"    Porta {port:<6} →  {banner}")

    # Salvataggio report
    save_report(args.target, open_ports, banners)


if __name__ == "__main__":
    main()
