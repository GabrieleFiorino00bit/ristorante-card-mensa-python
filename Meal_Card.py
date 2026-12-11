from UnsortedTableMap import UnsortedTableMap
from LinkedBinaryTree import LinkedBinaryTree
from ChainHashMap import ChainHashMap
import random
import os

# Database.txt sta nella stessa cartella di questo file
DATABASE = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'Database.txt')

class MealCard:

    def __init__(self):
        self.scelta = 0
        self.Nome_Cognome = UnsortedTableMap()
        self.credito = 0.00
        self.Id = 0
        self.hash = 0
        self.value = []
        self.numero_card = ""
        self.hashtable = ChainHashMap()
        self.decision_tree = LinkedBinaryTree()



    def carica_database(self):
        
        print('\n\n')
        
        try:
            with open(DATABASE) as f:
                contatti = f.read().split("\n\n")
                print("\t___________________________________Database____________________________________")
                indice = 0
                for contatto in contatti:
                    dettagli = contatto.split("\n")
                    #print(dettagli)
                    for dettaglio in dettagli:
                        dettaglio_diviso = dettaglio.split(":")
                        if dettaglio_diviso[0] == 'Nome':
                            self.Nome_Cognome['Nome,Cognome'] = dettaglio_diviso[1]
                        elif dettaglio_diviso[0] == 'Credito':
                            self.credito = float(dettaglio_diviso[1])
                        elif dettaglio_diviso[0] == 'Id':
                            self.Id = dettaglio_diviso[1]
                    self.hash = self.hashtable._hash_function(self.Nome_Cognome['Nome,Cognome'].lower())
                    if len(contatti)-2 < indice: 
                        print("",end="")
                    else:
                        indice += 1
                        self.value = [self.Id,self.credito,indice, self.Nome_Cognome['Nome,Cognome'].lower()]
                        self.hashtable._bucket_setitem(self.hash, self.Nome_Cognome['Nome,Cognome'].lower(), self.value)
                        print("\t-",indice,"\t",self.Nome_Cognome['Nome,Cognome'],"\t\tId:",self.Id,"\t\tCredito: ",self.credito)
                print("\t_______________________________________________________________________________")
        except IOError as e:
            raise Exception("Si è verificato un errore durante l'apertura del file: ", str(e))



    def esistenza_card(self):
        value = []
        nome_da_cercare  = str(input('\n\tInserisci Nome e Cognome del proprietario della Card: '))
        try:
            hash = self.hashtable._hash_function(nome_da_cercare.lower())
            #print(hash)
            value = self.hashtable._bucket_getitem(hash, nome_da_cercare.lower())
            print('\n\tHo trovato: ',nome_da_cercare.lower(),' con [ Id:',value[0],'] [ Credito:', value[1], "] [ indice: ",value[2],"]")
            return value ,True
        except KeyError:
            pass   # il messaggio lo stampa chi chiama esistenza_card()
        
        return value , False



    def Genera_Numero_Random(self):
        self.numero_card = ""
        for i in range(4):
            temp = str(int(random.random() * 100) + 1)
            self.numero_card += temp
        return self.numero_card
    
    def genera_albero(self):

        # l'albero si costruisce una volta sola: _add_root solleva ValueError se la radice esiste già
        if not self.decision_tree.is_empty():
            return self.decision_tree

        # Radice dell'albero decisionale
        self.decision_tree._add_root("\n\tBenvenuto,\tDigita:\n\n\t\t- registra_contatto\n\t\t- exit")

        # figlio sinistro dalla radice
        registrazione_persona = self.decision_tree._add_left(self.decision_tree.root(), "\n\t\tScegli tra:\n\n\t\t- inserire_credito\n\t\t- Credito_iniziale_defualt\n\n")

        credito_iniziale = self.decision_tree._add_left(registrazione_persona, "\n\t\tcredito_iniziale\n\n")
        self.decision_tree._add_left(credito_iniziale, "si")
        self.decision_tree._add_right(registrazione_persona, "no")

        # figlio destro della radice
        self.decision_tree._add_right(self.decision_tree.root(), "\n\t\t Digita:\t exit")     

        return self.decision_tree


    def avvia_albero(self):

        current_node = self.decision_tree.root()  # parto dalla radice dell'albero
        
        while True:

            print(current_node.element())
            self.scelta = input("\n\t\tInserisci la tua scelta: ")
            if self.scelta == 'exit':
        
                print("Arrivederci")
                break

            if self.scelta == 'registra_contatto':

                
                if self.decision_tree.left(current_node) is not None:
                    current_node = self.decision_tree.left(current_node)
                else:
                    print("Fine")
                    break
            
            #figli del primo nodo(sinistra)
            elif self.scelta == 'inserire_credito':
                nuovo_Nome_Cognome = str(input("\nInserisci Nome e Cognome: "))
                nuovo_credito = float(input("\n\tInserire un credito iniziale: "))
               
                id = self.Genera_Numero_Random()
                print("\n\tIl suo numero di card è: " + id)
                try:
                    with open(DATABASE, 'a') as f:
                        f.write("Nome:" + nuovo_Nome_Cognome + "\n")
                        f.write("Credito:" + str(nuovo_credito) + "\n")
                        f.write("Id:" + str(id) + "\n\n")
                
                        print("\n\tCredito aggiornato con successo.\n\n")
                except Exception as e:
                    print('\n\tErrore nel salvataggio della nuova Card: '+str(e))
                
                current_node = self.decision_tree.root()


            elif self.scelta == 'Credito_iniziale_defualt':
                nuovo_Nome_Cognome = str(input("\nInserisci Nome e Cognome: "))
                nuovo_credito = 9.99
                print("\n\t\tViene settato il credito di default: ", nuovo_credito)
                id = self.Genera_Numero_Random()
                print("\n\t\tIl suo numero di card è: " + id,"\n")

                try:
                    with open(DATABASE, 'a') as f:
                        f.write("Nome:" + nuovo_Nome_Cognome + "\n")
                        f.write("Credito:" + str(nuovo_credito) + "\n")
                        f.write("Id:" + str(id) + "\n\n")
                
                        print("\n\tCredito aggiornato con successo.\n\n")
                except Exception as e:
                    print('\n\tErrore nel salvataggio della nuova Card: '+str(e))
                current_node = self.decision_tree.root()
            

            else:
                print("\n\t\tScelta Errata!  inserisci nuovamente l'azione da compiere!\n")

            if current_node is None:
                print("Fine dell'albero!\n")
                break

    def genera_card(self):
        
        nuovo_Nome_Cognome = str(input("\nInserisci Nome e Cognome: "))
       
        print(nuovo_Nome_Cognome)
        print("\n\tSi vuole inserire un credito iniziale: [s/n]")
        if input().lower() == "s":
            nuovo_credito = float(input("\n\tInserire il valore: "))
        else:
            print("\n\tViene settato il credito di default")
            nuovo_credito = 99.99
        id = self.Genera_Numero_Random()
        print("\n\tIl suo numero di card è: " + id)
        
        try:
            with open(DATABASE, 'a') as f:
                f.write("Nome:" + nuovo_Nome_Cognome + "\n")
                f.write("Credito:" + str(nuovo_credito) + "\n")
                f.write("Id:" + str(id) + "\n\n")
                
                print("\n\tCredito aggiornato con successo.\n\n")
        except Exception as e:
            print('\n\tErrore nel salvataggio della nuova Card: '+str(e))





    def ricarica(self):
        (self.value, bol) = self.esistenza_card()

        if not bol:   # Card non trovata: niente da ricaricare
            print('\n\tCard non trovata.')
            return

        print("\n\tDi quanto si vuole ricaricare?",end = ": ")
        ricarica = float(input())
        self.value[1] += ricarica
        num = round(self.value[1],2)
        print("\n\tIl nuovo credito è: " +str(num))
        try:
            with open(DATABASE) as f:
                contatti = f.read().split("\n\n")
                linee_aggiornate = []
                contatto_letto = []
                trova_contatto_da_aggiornare = False
                indice2 = 0
                for contatto in contatti:
                    dettagli = contatto.split("\n")
                    for dettaglio in dettagli:
                        dettaglio_diviso = dettaglio.split(":")
                        if dettaglio_diviso[0] == 'Nome':
                            self.Nome_Cognome['Nome,Cognome'] = "Nome:", dettaglio_diviso[1].lower()
                            if self.Nome_Cognome['Nome,Cognome'] == ("Nome:",self.value[3]):
                                trova_contatto_da_aggiornare= True
                        elif dettaglio_diviso[0] == 'Credito':
                            if trova_contatto_da_aggiornare == True:
                                num = round(self.value[1],2)
                                self.credito =("Credito:",str(num))
                                trova_contatto_da_aggiornare= False
                            else:
                                num = dettaglio_diviso[1]
                                self.credito = ("Credito:",str(num))
                        elif dettaglio_diviso[0] == 'Id':
                            self.Id = "Id:",dettaglio_diviso[1]
                    linee_aggiornate = [self.Nome_Cognome['Nome,Cognome'],self.credito,self.Id ]
                    
                    if len(contatti)-1 == indice2:
                        print("",end = "")
                    else:
                        indice2+=1 
                        contatto_letto.append(linee_aggiornate)
        except Exception as e:
            print('\n\tErrore nella lettura del credito: '+str(e))
           
        try:
            with open(DATABASE, 'w') as f:
                for contatto in contatto_letto:
                    for dettaglio in contatto:
                        for elemento in dettaglio:
                            f.write(elemento)
                        f.write("\n")
                    f.write("\n")
                print("\n\tCredito aggiornato con successo.\n\n")
        except Exception as e:
            print('\n\tErrore nel salvataggio del credito: '+str(e))





    def aggiorna_database(self, saldo_restante_o_attuale, nome):
        if saldo_restante_o_attuale >= 0:
            num = round(saldo_restante_o_attuale,2)
        elif saldo_restante_o_attuale <0: 
            num = 0.00
          
        print("\n\tAggiorno il credito di ",nome," a: " +str(num)," €")
        try:
            with open(DATABASE) as f:
                contatti = f.read().split("\n\n")
                linee_aggiornate = []
                contatto_letto = []
                trova_contatto_da_aggiornare = False
                indice2 = 0
               
                for contatto in contatti:
                    dettagli = contatto.split("\n")
                    for dettaglio in dettagli:
                        dettaglio_diviso = dettaglio.split(":")
                        if dettaglio_diviso[0] == 'Nome':
                            self.Nome_Cognome['Nome,Cognome'] = "Nome:", dettaglio_diviso[1].lower()
                            if self.Nome_Cognome['Nome,Cognome'] == ("Nome:",nome.lower()):
                                trova_contatto_da_aggiornare= True
                        elif dettaglio_diviso[0] == 'Credito':
                            if trova_contatto_da_aggiornare == True:
                                self.credito =("Credito:",str(num))
                                trova_contatto_da_aggiornare= False
                            else:
                                num2 = dettaglio_diviso[1]
                                self.credito = ("Credito:",str(num2))
                        elif dettaglio_diviso[0] == 'Id':
                            self.Id = "Id:",dettaglio_diviso[1]
                    linee_aggiornate = [self.Nome_Cognome['Nome,Cognome'],self.credito,self.Id ]

                    if len(contatti)-1 == indice2:   # salta solo il blocco vuoto finale (con -2 si perdeva l'ultima Card)
                        print("",end="")
                    else:
                        indice2+=1
                        contatto_letto.append(linee_aggiornate)
        except Exception as e:
            print('\n\tErrore nella lettura del credito: '+str(e))
            print(contatto_letto)
        try:
            with open(DATABASE, 'w') as f:
                for contatto in contatto_letto:
                    for dettaglio in contatto:
                        for elemento in dettaglio:
                            f.write(elemento)
                        f.write("\n")
                    f.write("\n")
                print("\n\tCredito aggiornato con successo.\n\n")
        except Exception as e:
            print('\n\tErrore nel salvataggio del credito: '+str(e))
       # sleep(1)
        try:
            Nome_Cognome = UnsortedTableMap()
            indice3 = 0
            with open(DATABASE,'r') as f:
                contatti = f.read().split("\n\n")
                print("\t___________________________________Database____________________________________")
                for contatto in contatti:
                    dettagli = contatto.split("\n")
                    for dettaglio in dettagli:
                        dettaglio_diviso = dettaglio.split(":")
                        if dettaglio_diviso[0] == 'Nome':
                            Nome_Cognome['Nome,Cognome'] = dettaglio_diviso[1]
                        elif dettaglio_diviso[0] == 'Credito':
                            credito = float(dettaglio_diviso[1])
                        elif dettaglio_diviso[0] == 'Id':
                            Id = dettaglio_diviso[1]
                    if len(contatti)-2 < indice3: 
                        print("",end="")
                    else:
                        
                        indice3 += 1
                        print("\t-",indice3,"\t",Nome_Cognome['Nome,Cognome'],"\t\tId:",Id,"\t\tCredito: ",credito)
                print("\t_______________________________________________________________________________")            
        except IOError as e:
            raise Exception("Si è verificato un errore durante l'apertura del file: ", str(e))




    def saldo_restante(self):
        (self.value, bol) = self.esistenza_card()
        if bol:
            print("\n\n\t\tIl saldo restante di",self.value[3]," è: " + str(self.value[1]))
            return self.value[1] , self.value[3]
        return None , None
    



    def start(self):

        print("\n\n\t\t\tBenvenuti nel nostro FastFood!")
        
        while True:

            print("\n\n\tEffettua la tua scelta!")
            print("\tDigita 1 per creare una card")
            print("\tDigita 2 per ricaricare")
            print("\tDigita 3 per mostrare il saldo restsante")
            print("\tDigita 0 per uscire")

            self.scelta = str(input("\n\tScelta: "))

            if self.scelta == '1':
                
                self.genera_albero()
                self.avvia_albero()

            elif self.scelta == '2':
                self.carica_database()
                self.ricarica()

            elif self.scelta == '3':
                self.carica_database()
                saldo_restante, nome = self.saldo_restante()
                if saldo_restante is None:
                    print('\n\tCard non trovata.')

            elif self.scelta == '0':
                break

            else:
                print("La scelta da lei inserita è errata")

"""
if __name__ == "__main__":
    meal_card = MealCard()

    meal_card.genera_albero()
    meal_card.avvia_albero()
    """