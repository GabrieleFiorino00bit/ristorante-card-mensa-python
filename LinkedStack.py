from empty import Empty

class LinkedStack:
    """
    Implementazione di una pila LIFO utilizzando una lista semplicemente concatenata concatenata
    """
    #------------------------------ classe innestata-------------------------------
    class _Node: #classe Node innestata (non pubblica)
        """
        Classe leggera per la memorizzazione di un Nodo collegato singolarmente
        """
        __slots__ = '_element','_next' #per una migliore gestione della memoria

        def __init__(self, element, next):
            """
            Inizializza i campi di un nodo
            """
            self._element = element
            self._next= next

    #-------------------------------metodi pila-----------------------------------

    def __init__(self):
        """
        creazione pila
        """
        self._head = None #riferimento dal nodo iniziale
        self._size = 0

    def __len__(self):
        """
        Restituisce in numero di elementi presenti nella pila (nodi nella lista)
        """
        return self._size

    def is_empty(self):
        """
        Restituisce True se le pila è vuota
        """
        return self._size == 0

    def push(self, e):
        """
        Inserimento di un elemento nella pila
        """
        self._head = self._Node(e,self._head)
        self._size += 1

    def top(self):
        """
        Restituisce l'elemento in testa alla pila
        """
        if self.is_empty():
            raise Empty('La pila è vuota')
        return self._head._element


    def pop(self):

        """
        Restituisce l'elemento in cima alla pila e lo elimina (restituisce la testa della lista e la elimina)
        """
        if self.is_empty():
            raise Empty('La pila è vuota')
        answer = self._head._element
        self._head = self._head._next #la nuova testa diventa il riferminento al nodo successivo della precedente
        self._size -= 1
        return answer
