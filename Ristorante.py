from UnsortedTableMap import UnsortedTableMap
from HeapPriorityQueue import HeapPriorityQueue
from ChainHashMap import ChainHashMap
from ArrayQueue import ArrayQueue
import time
class Prodotto:

    def __init__(self, id, titolo, prezzo):
        self.id = id
        self.titolo = titolo
        self.prezzo = prezzo
        

class Ristorante:

    def __init__(self):
        self.piatto = 0
        self.secondo_piatto= 0
        self.bibita = 0
        self.conserva_scelte_del_menu = []
        self.menu_primi = UnsortedTableMap()
        self.menu_bibite = UnsortedTableMap()
        self.menu_contorno = UnsortedTableMap()
        self.scelta = 0
        self.coda = ArrayQueue()
        self.totale = 0.0
    


    def inizializza_Menu(self):

        self.menu_primi[0] = Prodotto(0, "Spaghetti alla carbonara", 13.49)
        self.menu_primi[1] = Prodotto(1, "Lasagne alla bolognese", 14.59)
        self.menu_primi[2] = Prodotto(2, "Penne al sugo", 13.99)
        self.menu_primi[3] = Prodotto(3, "Gnocchi al pesto", 12.99)
        self.menu_contorno[0] = Prodotto(0, "Insalata mista", 3.99)
        self.menu_contorno[1] = Prodotto(1, "Melanzane alla parmigiana", 4.99)
        self.menu_contorno[2] = Prodotto(2, "Zucchine ripiene", 5.99)
        self.menu_contorno[3] = Prodotto(3, "Pomodori al basilico", 2.99)
        self.menu_bibite[0] = Prodotto(0, "Birra", 3.99)
        self.menu_bibite[1] = Prodotto(1, "Vino", 14.99)
        self.menu_bibite[2] = Prodotto(2, "Coca Cola", 1.99)
        self.menu_bibite[3] = Prodotto(3, "Acqua", 0.99)

    

    def mostra_categorie(self):
        hashtable = ChainHashMap()
        
        print("\n\n\t________ Benvenuto nella nostro ristorante Italiano ________")
        print("\n\n\t\tSeleziona 1 per il piatto principale")
        print("\t\tSeleziona 2 per il contorno")
        print("\t\tSeleziona 3 per la bibita")
        print("\t\tSeleziona 4 per scoprire il menù più conveniente")
        print("\t\tSeleziona 5 per stampare il prezzo totale delle scelte (Scontrino)")
        print("\t\tSeleziona 0 per uscire")
        self.scelta = str(input("\n\t\tInserisci la tua scelta: "))
     
        if self.scelta == '1':
            print('\n\n')
            
            for i in range(len(self.menu_primi)):# stampo e carico nella tabella hash nomi e id dei primi piatti
                print(f"\t\t{self.menu_primi[i].id} - {self.menu_primi[i].titolo} - €{self.menu_primi[i].prezzo}")
                hash = hashtable._hash_function(self.menu_primi[i].titolo)
                hashtable._bucket_setitem(hash, self.menu_primi[i].titolo, self.menu_primi[i].id)

            self.piatto = int(input("\n\t\tSeleziona il piatto: "))
            if self.piatto >= 0  and self.piatto < 4:
                # calcolo l'hash per il nome del piatto 
                self.indice_hash = hashtable._hash_function(self.menu_primi[self.piatto].titolo)
            
                # estraggo l'id del piatto dalla tabella cercando nella locazione "hash" il "nome del piatto" 
                self.indice_del_piatto_selezionato = hashtable._bucket_getitem(self.indice_hash,self.menu_primi[self.piatto].titolo)
            
                # inserisco in una pila una lista contenente i dati del piatto selezionato
                lista = [self.menu_primi[self.indice_del_piatto_selezionato].id,self.menu_primi[self.indice_del_piatto_selezionato].titolo,self.menu_primi[self.indice_del_piatto_selezionato].prezzo]
            
                self.coda.enqueue(lista)
            
            else:
                print("\n\t\tLa scelta da lei effettuata non è valida\n")
          
        elif self.scelta == '2':
            print('\n\n')
          
            for i in range(len(self.menu_contorno)):

                print(f"\t\t{self.menu_contorno[i].id} - {self.menu_contorno[i].titolo} - €{self.menu_contorno[i].prezzo}")
                hash2 = hashtable._hash_function(self.menu_contorno[i].titolo)
                hashtable._bucket_setitem(hash2, self.menu_contorno[i].titolo, self.menu_contorno[i].id)

            self.secondo_piatto = int(input("\n\tScegli il contorno: "))
            if self.secondo_piatto >= 0  and self.secondo_piatto < 4:
                # calcolo l'hash per il nome del piatto 
                self.indice_hash2 = hashtable._hash_function(self.menu_contorno[self.secondo_piatto].titolo)
            
                # estraggo l'id del piatto dalla tabella cercando nella locazione "hash" il "nome del piatto" 
                self.indice_del_secondo_piatto_selezionato = hashtable._bucket_getitem(self.indice_hash2,self.menu_contorno[self.secondo_piatto].titolo)

                # inserisco in una pila una lista contenente i dati del piatto selezionato
            
                lista2 = [self.menu_contorno[self.indice_del_secondo_piatto_selezionato].id, self.menu_contorno[self.indice_del_secondo_piatto_selezionato].titolo, self.menu_contorno[self.indice_del_secondo_piatto_selezionato].prezzo]
            
                self.coda.enqueue(lista2)
            else:
                print("\n\t\tLa scelta da lei effettuata non è valida\n")
          
            
            
        elif self.scelta == '3':
            print('\n\n')
           
            for i in range(len(self.menu_bibite)):
                print(f"\t\t{self.menu_bibite[i].id} - {self.menu_bibite[i].titolo} - €{self.menu_bibite[i].prezzo}")
                hash3 = hashtable._hash_function(self.menu_bibite[i].titolo)
                hashtable._bucket_setitem(hash3, self.menu_bibite[i].titolo, self.menu_bibite[i].id)
            self.bibita = int(input("\n\tScegli la bibita: "))
            if self.bibita >= 0  and self.bibita < 4:
                # calcolo l'hash per il nome del piatto 
                self.indice_hash3 = hashtable._hash_function(self.menu_bibite[self.bibita].titolo)
            
                # estraggo l'id del piatto dalla tabella cercando nella locazione "hash" il "nome del piatto" 
                self.indice_della_bibita_selezionata = hashtable._bucket_getitem(self.indice_hash3,self.menu_bibite[self.bibita].titolo)
            
                # inserisco in una pila una lista contenente i dati del piatto selezionato
            
                lista3 = [self.menu_bibite[self.indice_della_bibita_selezionata].id,self.menu_bibite[self.indice_della_bibita_selezionata].titolo,self.menu_bibite[self.indice_della_bibita_selezionata].prezzo]
            
                self.coda.enqueue(lista3)
            
              
            else:
                print("\n\t\tLa scelta da lei effettuata non è valida\n")

        elif self.scelta == '4':
            self.richiedi_il_menu_conveniente()
        elif self.scelta == '5':
        
            self.totale = self.riepilogo()
            
        elif self.scelta == '0':
            exit()
        else:
            print("\n\t\tLa scelta da lei effettuata non è valida\n")
            self.mostra_categorie()
            totale = self.menu()
        
        


    def riepilogo(self):
        print("\n\n\t\t------------------------------------------")
        print('\t\tRistorante "kore" di Milano')
        print("\t\tVia Brombeis, 123")
        print("\t\tData: ",time.ctime())
        print("\t\tTel: 0934 823 8387")
        print("\t\tP.IVA: 147653982346")
        print("\t\t------------------------------------------")
        for i in range(len(self.coda)):
            self.conserva_scelte_del_menu = self.coda.dequeue()
            # stampa i prodotti selezionati
            print('\t\t',self.conserva_scelte_del_menu[1],'\t',self.conserva_scelte_del_menu[2],' €' )
            self.totale += self.conserva_scelte_del_menu[2]
        print("\t\t------------------------------------------")
        print("\t\tTOTALE:\t", round(self.totale,2),' €\n')
        return self.totale



    def menu(self):
        #self.scelta = int(input('\n\t\t\tScelta: '))

        while int(self.scelta) > 0 and int(self.scelta) < 5 :#and int(self.indice < 10):
            self.mostra_categorie()
        return round(self.totale,2)
            
    
    
    def richiedi_il_menu_conveniente(self):     

        print("\n\t_________menu con il prezzo più conveniente________\n")

        heap_primi = HeapPriorityQueue()
        for prodotto in self.menu_primi:
            heap_primi.add(self.menu_primi[prodotto].prezzo, prodotto)
        (prezzo , indice1) = heap_primi.min()
        print(f"\t\t{self.menu_primi[indice1].id} - {self.menu_primi[indice1].titolo} - €{self.menu_primi[indice1].prezzo}")

        heap_contorni = HeapPriorityQueue()
        for prodotto in self.menu_contorno:
            heap_contorni.add(self.menu_contorno[prodotto].prezzo, prodotto)
        (prezzo , indice2) = heap_contorni.min()
        print(f"\t\t{self.menu_contorno[indice2].id} - {self.menu_contorno[indice2].titolo} - €{self.menu_contorno[indice2].prezzo}")

        heap_bibite = HeapPriorityQueue()
        for prodotto in self.menu_bibite:
            heap_bibite.add(self.menu_bibite[prodotto].prezzo, prodotto)
        (prezzo , indice3) = heap_bibite.min()
        print(f"\t\t{self.menu_bibite[indice3].id} - {self.menu_bibite[indice3].titolo} - €{self.menu_bibite[indice3].prezzo}")
        totale_conveniente = self.menu_primi[indice1].prezzo + self.menu_contorno[indice2].prezzo + self.menu_bibite[indice3].prezzo
        print("\n\t\tTotale del menu conveniente:\t", round(totale_conveniente,2),' €')
        self.conferma = str(input("\n\tConfermi la scelta del menu più conveniente? [s/n]"))

        if self.conferma.lower() == "s":
            print("\n\t\tOrdinazione effettuata con successo")
        
            lista_conveniente_primi    = [self.menu_primi[indice1].id   , self.menu_primi[indice1].titolo   , self.menu_primi[indice1].prezzo]           
            lista_conveniente_contorni = [self.menu_contorno[indice2].id, self.menu_contorno[indice2].titolo, self.menu_contorno[indice2].prezzo]
            lista_conveniente_bibita   = [self.menu_bibite[indice3].id  , self.menu_bibite[indice3].titolo  , self.menu_bibite[indice3].prezzo]
            
            self.coda.enqueue(lista_conveniente_primi)
            self.coda.enqueue(lista_conveniente_contorni)
            self.coda.enqueue(lista_conveniente_bibita)
            self.mostra_categorie()
            self.totale = self.menu()
           

        elif self.conferma.lower() == "n":
            self.mostra_categorie()
            self.totale =self.menu()
        else:
            self.mostra_categorie()
            self.totale =self.menu()