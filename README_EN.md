# Port Scanner via TOR/SOCKS5

A script for scanning open ports on a list of URLs, operating through a SOCKS5 proxy (e.g., TOR) for anonymity.

> ⚠️ **Disclaimer:** This tool is intended exclusively for educational purposes and testing your own infrastructure. Scanning ports of other systems without permission is illegal.

## Features

- Loads a URL list from a text file
- Resolves domains to IPs via `socket.gethostbyname()`
- Scans a list of popular ports: `22, 80, 81, 82, 443, 554, 1883, 1900, 3306, 5000, 7000, 5432, 8000, 8888, 27017`
- All traffic is routed through a SOCKS5 proxy (TOR)
- Saves results to `data/port.txt`
- The `pobierz_baner()` function allows retrieving the server banner from an open port

## Configuration

1. Copy `.env.example` to `.env` and fill in the proxy details:
```bash
cp .env.example .env
```

2. Add URLs to `data/url.txt` (one per line):
```
https://example.com
```

3. Run:
```bash
python skan_port.py
```

## Requirements

```bash
pip install requests PySocks python-dotenv
```

Python 3.x
