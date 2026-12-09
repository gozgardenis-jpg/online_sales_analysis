# Analiza vânzărilor online

Proiect Python pentru gestionarea inventarului și a coșului de cumpărături.

## Rulare

`python main.py`

Programul selectează aleatoriu trei produse distincte aflate în stoc, adaugă
câte o bucată din fiecare în coș și afișează produsele și totalul de plată.
Rulările pot afișa produse diferite.

## Clase

- `Product` păstrează numele, prețul și cantitatea unui produs. Poate afișa
  aceste date și actualiza cantitatea.
- `ProductManager` gestionează inventarul. Poate adăuga și afișa produsele,
  calcula valoarea inventarului și elimina un produs după nume.
- `Cart` adaugă produse în coș, afișează conținutul și calculează totalul.
  Cantitatea din coș este ținută separat de cantitatea din inventar.

Funcțiile de afișare a inventarului rămân disponibile în ProductManager.
Demonstrația finală din main.py afișează coșul, conform etapei de îmbinare.

Git ignoră fișierul local `config.json` și capturile de ecran.
