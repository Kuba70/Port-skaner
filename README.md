# Skaner Portów przez TOR/SOCKS5

Skrypt do skanowania otwartych portów na liście adresów URL, działający przez proxy SOCKS5 (np. TOR) dla anonimowości.

> ⚠️ **Disclaimer:** Narzędzie przeznaczone wyłącznie do celów edukacyjnych i testowania własnej infrastruktury. Skanowanie portów cudzych systemów bez zgody jest nielegalne.

## Funkcje

- Wczytuje listę URL z pliku tekstowego
- Rozwiązuje domenę na IP przez `socket.gethostbyname()`
- Skanuje listę popularnych portów: `22, 80, 81, 82, 443, 554, 1883, 1900, 3306, 5000, 7000, 5432, 8000, 8888, 27017`
- Całość przechodzi przez proxy SOCKS5 (TOR)
- Wyniki zapisuje do `data/port.txt`
- Funkcja `pobierz_baner()` pozwala pobrać banner serwera z otwartego portu

## Konfiguracja

1. Skopiuj `.env.example` jako `.env` i uzupełnij dane proxy:
```bash
cp .env.example .env
```

2. Dodaj adresy URL do `data/url.txt` (jeden na linię):
```
https://example.com
```

3. Uruchom:
```bash
python skan_port.py
```

## Wymagania

```bash
pip install requests PySocks python-dotenv
```

Python 3.x
