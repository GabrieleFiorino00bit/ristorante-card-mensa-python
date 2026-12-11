# 🍝 Ristorante

Gestionale da terminale per un ristorante, scritto in Python: ordini dal menù, menù più conveniente, card prepagata e assegnazione dei tavoli.
È stato l'elaborato d'esame di **Algoritmi e Strutture Dati** (Ingegneria Informatica, Università degli Studi di Enna "Kore"), e ogni funzione si appoggia a una struttura dati implementata da zero.

**Autori:** Gabriele Fiorino, Francesco La Ferrera

---

## Cosa fa

Il programma è diviso in due classi principali.

**`Ristorante`**: il cliente trova un menù fisso con primi, contorni e bibite. Può comporre il proprio menù oppure farsi proporre quello più conveniente (il prezzo più basso per ogni portata). Alla fine riceve lo scontrino con il totale.

**`MealCard`**: gestisce i pagamenti con la card del locale. Si può creare una nuova card, ricaricarla e controllare il saldo. I clienti e i loro crediti sono salvati in `Database.txt`.

Dal menù principale si può anche chiedere un **tavolo**: il programma mostra quelli liberi e il cliente sceglie in base al numero di posti.

## Strutture dati

| Struttura | Classe | A cosa serve |
|---|---|---|
| Mappa | `UnsortedTableMap` | contiene le portate del menù (primi, contorni, bibite) |
| Tabella hash | `ChainHashMap` | memorizza i piatti delle comande e le card, usando come chiave l'hash del nome |
| Heap | `HeapPriorityQueue` | trova il piatto meno caro di ogni portata, con il prezzo come priorità |
| Coda | `ArrayQueue` | conserva in ordine i piatti scelti dal cliente, per lo scontrino |
| Albero | `LinkedBinaryTree` | albero di decisione che guida la creazione di una card |
| Coda prioritaria | `UnsortedPriorityQueue` (su `PositionalList`) | prenotazione e assegnazione dei tavoli |

Nella cartella ci sono anche le altre strutture viste nel corso (`LinkedStack`, `LinkedDeque`, `CircularQueue`, `ProbeHashMap`, `SortedPriorityQueue`, …).

## Metodi principali

**`Ristorante`** (`Ristorante.py`)

| Metodo | Cosa fa |
|---|---|
| `inizializza_Menu()` | carica nelle mappe i piatti del menù con id, nome e prezzo |
| `mostra_categorie()` | mostra le portate, registra la scelta del cliente e la inserisce nella coda dell'ordine |
| `menu()` | ripropone le categorie finché il cliente ordina e restituisce il totale |
| `richiedi_il_menu_conveniente()` | costruisce un heap per portata, propone il menù più economico e, se confermato, lo aggiunge all'ordine |
| `riepilogo()` | svuota la coda dell'ordine e stampa lo scontrino con il totale |

**`MealCard`** (`Meal_Card.py`)

| Metodo | Cosa fa |
|---|---|
| `carica_database()` | legge `Database.txt` e inserisce ogni card nella tabella hash |
| `esistenza_card()` | cerca una card per nome e cognome nella tabella hash |
| `genera_albero()` / `avvia_albero()` | costruiscono e percorrono l'albero di decisione per registrare un nuovo cliente |
| `genera_card()` | crea la card con credito iniziale (scelto o di default) e la salva nel database |
| `Genera_Numero_Random()` | genera il numero della card |
| `ricarica()` | aggiunge credito a una card esistente |
| `saldo_restante()` | mostra il credito residuo |
| `aggiorna_database()` | riscrive il credito dopo un pagamento |

## Avvio

Serve solo Python 3, senza librerie esterne:

```bash
python3 Main.py
```

Dal menù iniziale:

```
Premere 1 per effettuare un ordine
Premere 2 per eseguire operazioni sulle Card Mensa
Premere 3 per verificare la disponibilità dei tavoli
Premere 0 per uscire
```

I nomi in `Database.txt` sono inventati e servono per provare i pagamenti con la card.

## Relazione

La relazione dell'elaborato è in [`docs/`](docs/).
