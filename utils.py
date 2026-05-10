from colorama import init, Fore, Style

init(autoreset=True)


def print_banner():
    """
    Stampa il banner ASCII del programma all avvio.
    """
    print(Fore.CYAN + Style.BRIGHT + """
    =====================================================
              ADVANCED PORT SCANNER v2.0
    =====================================================
    """ + Style.RESET_ALL)
