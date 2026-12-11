from Ristorante import Ristorante
from Meal_Card import MealCard
import random
from PositionalList import PositionalList
from UnsortedPriorityQueue import UnsortedPriorityQueue
import os
import time

def gestisci_ristorante():
    ristorante = Ristorante()
    ristorante.inizializza_Menu()
    ristorante.mostra_categorie()
    totale =ristorante.menu()

    if totale == 0:   # scontrino a zero: niente da pagare, non si chiede la card
        print("\n\t\tNessun prodotto ordinato, non c'è niente da pagare.\n")
        return

    criterio_di_pagamento = str(input("\n\t\tDesideri pagare con Card??[s/n]: "))
    if criterio_di_pagamento == 's':
        meal_card = MealCard()
        meal_card.carica_database()
        # se il nome non è nel database saldo_restante() restituisce (None, None):
        # la sottrazione dà TypeError e si richiede il nome
        while True:
            saldo_restante, nome = meal_card.saldo_restante()
            try:
                pagamento_con_Card = saldo_restante - totale
                break
            except TypeError:
                print("\n\t\tCard non trovata: riprova con Nome e Cognome del proprietario.")
        if pagamento_con_Card < 0:
            print("\n\t\tLa carta non ha abbastanza soldi per efftuare il pagamento\n\n\t\tBisogna versare una differenza di: ", abs(round(pagamento_con_Card,2))," €\n\n")
        elif pagamento_con_Card > 0:
            print("\n\t\tIl pagamento con Card è andato a buon fine.\n\n\t\tRimangono sul conto Card: ",round(pagamento_con_Card,2)," €\n\n")
        meal_card.aggiorna_database(pagamento_con_Card, nome)
    elif criterio_di_pagamento == 'n':
        print("\n\n\tGrazie e Arriverderci!\n\n")
    else:
        print("\n\n\t\tLa scelta da lei effettuata è errata:\n")

def gestisci_Card_e_poi_ristorante():
    meal_card = MealCard()
    #meal_card.carica_database()
    meal_card.start()
    gestisci_ristorante()


def tavoli():
    tavoli_ristorante = UnsortedPriorityQueue()

    # invento dei tavoli iniziali con (n.tavolo, n.posti)
    for i in range(1, 6):
        # Genera un numero casuale per indicare se il tavolo è occupato o libero
        if random.random() < 0.7:
            stato_tavolo = "Occupato"
        else:
            stato_tavolo = "Libero"
        # Aggiunge il tavolo alla coda prioritaria con priorità casuale
        tavoli_ristorante.add(random.randint(1, 8),  stato_tavolo)
    scelta_del_tavolo = str(input("\n\n\t\tDesidera sedersi al tavolo?[s/n]"))
    if scelta_del_tavolo == 's':
        # Stampa lo stato di tutti i tavoli
        print('\n\n\t\tResti in attesa:', end= '')
        conta_tempo = 0
        for _ in range(random.randint(5,9)):
            conta_tempo += 1
            if _ % 3 == 0:
                os.system('cls' if os.name == 'nt' else 'clear')
                print('\n\n\t\tResti in attesa:', end= '')
                print('.', end= '', flush= True)
                time.sleep(1)
            else:
                print('.', end= '', flush= True)
                time.sleep(1)
        print("\n\n\t\tLe posso consigliare:")
        conta = 1
        tavolo_libero  =[]
        while not tavoli_ristorante.is_empty():
            tavolo = tavoli_ristorante.remove_min()
            #print("\t\tTavolo:", tavolo[0], "Posti:", tavolo[1])
            if tavolo[1] == "Libero":
                tavolo_libero.append(tavolo[0])
                print("\n\t\til tavolo da ", tavolo[0]," posti che risulta momentaneamente ", tavolo[1])
            else:
                conta +=1
        if conta == 6:
            print("\n\t\tMi dispiace, al momento non abbiamo tavoli Liberi")
        else:
        
            if conta  == 5 :
                print("\n\t\tSi accomodi pure al tavolo Libero da ",tavolo_libero," posti")
            else:
                scelta_dei_posti = int(input("\n\tMi indichi il tavolo con il numero di posti che preferisce tra quelli sovraelencati,\n\t oppure prema 0 se nessuno dei tavoli elencati è di suo gradimento: "))
                for tavoli in tavolo_libero:
                    #print(tavoli)
                    if tavoli == scelta_dei_posti:
                        print("\n\t\tSi accomodi pure al tavolo Libero da ",str(scelta_dei_posti)," posti")
                if scelta_dei_posti == 0:
                    print("\n\t\tCi scusi per il disagio")
                    
    if scelta_del_tavolo == 'n':
        print()

       

def menu():
    log = True
    scelta = str(input("\n\n\t\tPremere 1 per effetuare un ordine \n\t\tPremere 2 per eseguire operazioni sulle Card Mensa\n\t\tPremere 3 per verificare la disponibilità dei tavoli\n\t\tPremere 0 per uscire\n\n\t\tScelta: "))
    if scelta == '1':
        gestisci_ristorante()
    elif scelta == '2':
       gestisci_Card_e_poi_ristorante()
    elif scelta == '3':
       tavoli()
       
    elif scelta == '0':
        log = False
    else:
        print("\n\n\t\tLa scelta da lei effettuata è errata:\n")
    return log

if __name__ == "__main__":
 
   log = menu()
   while log:
        log = menu()
        

    
   