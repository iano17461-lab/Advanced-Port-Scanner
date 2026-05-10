# Advanced Port Scanner

**Progetto per Portfolio** | Cyber Security & Network Administration

Un port scanner sviluppato in Python che utilizza Nmap per eseguire scansioni TCP affidabili con service e version detection automatica.

---

## Obiettivo del Progetto

Creare uno strumento pratico per il riconoscimento della rete (reconnaissance), utile sia per attivita di pentesting che per hardening e monitoring di infrastrutture.

Questo e il secondo progetto nel percorso di Cybersecurity e Network Administration.

---

## Funzionalita Implementate

- Scansione TCP di range di porte personalizzabili
- Service e Version Detection tramite Nmap (-sV)
- Banner grabbing automatico per ogni porta aperta
- Filtraggio automatico dei falsi positivi (tcpwrapped)
- Report dettagliato in formato JSON con timestamp
- Interfaccia CLI con argparse (range, lista o porta singola)
- Gestione errori completa: host non raggiungibile, nmap assente, permessi
- Color output per maggiore leggibilita

---

## Tecnologie Utilizzate

- Python 3.10+
- python-nmap (wrapper per Nmap)
- colorama (output colorato nel terminale)
- Nmap (engine di scanning sottostante)
- argparse (interfaccia a riga di comando)

---

## Installazione e Utilizzo

### Prerequisiti

- Installare [Nmap](https://nmap.org/download.html) sul proprio sistema
- Python 3.10 o superiore

### Setup

```bash
git clone https://github.com/tuo-username/advanced-port-scanner.git
cd advanced-port-scanner
pip install -r requirements.txt
```

### Esempi di Utilizzo

```bash
# Scansione range standard
python main.py scanme.nmap.org

# Range personalizzato
python main.py scanme.nmap.org -p 1-1000

# Porte specifiche
python main.py 192.168.1.1 -p 80,443,22,3389

# Porta singola
python main.py 10.0.0.5 -p 443
```

---

## Struttura del Progetto

```
advanced-port-scanner/
  main.py        # Punto di ingresso e CLI
  scanner.py     # Logica di scansione con python-nmap
  reporter.py    # Salvataggio report JSON
  utils.py       # Funzioni di utilita (banner)
  requirements.txt
  .gitignore
  reports/       # Generata automaticamente, esclusa da git
```

---

## Esempio di Output

```
[+] Porta 22    aperta  →  ssh OpenSSH 8.9p1
[+] Porta 80    aperta  →  http Apache httpd 2.4.7
[+] Porta 9929  aperta  →  nping-echo Nping echo

[+] Trovate 3 porte aperte.
[+] Report salvato: reports/scan_scanme_nmap_org_20260504_192301.json
```

---

## Note Legali

Utilizzare questo strumento solo su sistemi di proprieta o per cui si dispone di autorizzazione esplicita.
Il target scanme.nmap.org e fornito da Nmap Project per test legali e pubblici.
