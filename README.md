# Analiza vanzarilor online

Proiect Python pentru gestionarea inventarului si a cosului de cumparaturi.

## Rulare

`python main.py`

Programul selecteaza aleatoriu trei produse distincte aflate in stoc, adauga
cate o bucata din fiecare in cos si afiseaza produsele si totalul de plata.
Rularile pot afisa produse diferite.

## Clase

- `Product` pastreaza numele, pretul si cantitatea unui produs. Poate afisa
  aceste date si actualiza cantitatea.
- `ProductManager` gestioneaza inventarul. Poate adauga si afisa produsele,
  calcula valoarea inventarului si elimina un produs dupa nume.
- `Cart` adauga produse in cos, afiseaza continutul si calculeaza totalul.
  Cantitatea din cos este tinuta separat de cantitatea din inventar.

Functiile de afisare a inventarului raman disponibile in ProductManager.
Demonstratia finala din main.py afiseaza cosul, conform etapei de imbinare.

Git ignora fisierul local `config.json` si capturile de ecran.
