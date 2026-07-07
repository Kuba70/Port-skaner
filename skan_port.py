import socket
import requests
import random
from urllib.parse import urlparse
import socks
import os
from dotenv import load_dotenv

load_dotenv()
proxy = os.getenv("TOR_PROXY")
proxy_list = proxy.split(":")
proxy_list[1] = proxy_list[1].replace("/", "")
# Konfiguracja serwera proxy SOCKS5
socks.set_default_proxy(socks.SOCKS5, proxy_list[1], int(proxy_list[2]))

# Przypisanie nowego gniazda do domyślnego socketu w Pythonie
socket.socket = socks.socksocket


def pobierz_baner(ip, port):
    # Tworzymy obiekt socket (AF_INET = IPv4, SOCK_STREAM = TCP)
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    
    # Bardzo ważne: ustawiamy krótki timeout (np. 3 sekundy), 
    # żeby skrypt nie zawiesił się na amen, jeśli port jest zamknięty
    s.settimeout(3.0)
    
    try:
        print(f"Łączenie z {ip}:{port}...")
        s.connect((ip, port))
        
        # Odbieramy maksymalnie 1024 bajty danych przysłanych przez serwer
        baner = s.recv(1024)
        
        # Dekodujemy bajty na zwykły tekst (ignorując błędy kodowania)
        return baner.decode('utf-8', errors='ignore').strip()
        
    except socket.timeout:
        return "BŁĄD: Serwer nie odpowiedział w wyznaczonym czasie (Timeout)."
    except ConnectionRefusedError:
        return "BŁĄD: Połączenie odrzucone (Port prawdopodobnie zamknięty)."
    except Exception as e:
        return f"BŁĄD: {e}"
    finally:
        # Zawsze zamykamy połączenie na końcu
        s.close()
        
url = []
with open("data/url.txt", "r", encoding = "UTF-8") as zmienna:
    for line in zmienna:
        url.append(line.strip())
port = [22, 80, 81, 82, 443, 554, 1883, 1900, 3306, 5000, 7000, 5432, 8000, 8888, 27017]
port_zapis = open("data/port.txt", "a", encoding="UTF-8")
for line in url:
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    try:
        czyste_ip = socket.gethostbyname(urlparse(line).netloc)
        print(f"udalo sie dla domeny {line}")
        for p in port:
            s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            s.settimeout(2.0)  
            wynik = s.connect_ex((str(czyste_ip), int(p)))
            if wynik == 0:
                print(f"Port {p} jest otwarty dla domeny: {line}\n")
                port_zapis.write(f"Port {p} jest otwarty dla domeny: {line}\n")
            else:
                print(f"Port {p} jest zamkniety dla domeny: {line}\n")
            s.close()
    except socket.gaierror:
        print(f"Domena nie odpowiada {line}")

    finally:
        port_zapis.close()


#for i in range(len(url)):
#    try:
#      url[i] = socket.gethostbyname(urlparse(url[i]).netloc)
#      print(f"SUKCES!!! {url[i]}")
#    except socket.gaierror:
#        print(f"Nie udalo sie {url[i]}")
#for line in url:
#    try:
#        czyste_ip = socket.gethostbyname(urlparse(line).netloc)
#        print(f"udalo sie dla domeny {line}")
#    except socket.gaierror:
#        print(f"Domena nie odpowiada {line}")
#    for p in port:
#        s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
#        s.settimeout(2.0)  
#        a = "".join(line)
#        wynik = s.connect_ex((str(czyste_ip), int(p)))
#        if wynik == 0:
#            print(f"Port {p} jest otwarty dla domeny: {line}\n")
#            port_zapis.write(f"Port {p} jest otwarty dla domeny: {line}\n")
#        else:
#          print(f"Port {p} jest zamkniety dla domeny: {line}\n")
#        s.close()
