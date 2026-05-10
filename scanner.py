import nmap
from colorama import Fore, Style

def scan_range(host, start_port=1, end_port=1024, threads=50):
    """
    Esegue una scansione TCP sul target usando python-nmap.

    Usa -sV per il rilevamento del servizio e della versione,
    -T4 per velocizzare la scansione, -Pn per saltare il ping
    (utile su host che bloccano ICMP) e --open per restituire
    solo le porte effettivamente aperte.

    Restituisce una tupla (open_ports, banners):
      - open_ports (list[int]): porte aperte ordinate
      - banners    (dict):      porta -> descrizione servizio
    """
    open_ports = []
    banners = {}

    print(f"\n  Scansione di {Fore.CYAN}{host}{Style.RESET_ALL} "
          f"da porta {start_port} a {end_port}...\n")

    try:
        nm = nmap.PortScanner()
    except nmap.PortScannerError:
        print(f"  {Fore.RED}[!] Nmap non trovato. Installalo da https://nmap.org/download.html{Style.RESET_ALL}")
        return [], {}

    try:
        nm.scan(
            host,
            f"{start_port}-{end_port}",
            arguments='-sV -T4 --max-retries 2 -Pn --open'
        )
    except nmap.PortScannerError as e:
        print(f"  {Fore.RED}[!] Errore durante la scansione: {e}{Style.RESET_ALL}")
        return [], {}
    except KeyboardInterrupt:
        print(f"\n  {Fore.YELLOW}[~] Scansione interrotta dall utente.{Style.RESET_ALL}")
        return sorted(open_ports), banners

    # Nmap non trova host se non raggiungibile — gestiamo lista vuota
    if not nm.all_hosts():
        print(f"  {Fore.YELLOW}[-] Host non raggiungibile o nessuna risposta ricevuta.{Style.RESET_ALL}")
        return [], {}

    for host_ip in nm.all_hosts():
        for proto in nm[host_ip].all_protocols():
            for port_str in nm[host_ip][proto].keys():
                port = int(port_str)
                port_info = nm[host_ip][proto][port]
                state = port_info['state']

                if state == 'open':
                    service = port_info.get('name', 'unknown')
                    product = port_info.get('product', '')
                    version = port_info.get('version', '')

                    banner_text = f"{service} {product} {version}".strip()
                    if not banner_text or banner_text == "tcpwrapped":
                        banner_text = "Service detected"

                    # Escludiamo i servizi tcpwrapped — non forniscono
                    # informazioni utili e generano falsi positivi
                    if service != "tcpwrapped":
                        open_ports.append(port)
                        banners[port] = banner_text
                        print(f"  {Fore.GREEN}[+]{Style.RESET_ALL} Porta {port:<5} aperta  →  {banner_text}")

    if not open_ports:
        print(f"  {Fore.YELLOW}[-] Nessuna porta aperta trovata nel range specificato.{Style.RESET_ALL}")
    else:
        print(f"\n  {Fore.GREEN}[+] Trovate {len(open_ports)} porte aperte.{Style.RESET_ALL}")

    return sorted(open_ports), banners
