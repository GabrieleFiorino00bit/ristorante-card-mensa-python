from empty import Empty

class LinkedQueue:
    """
    Implementa una coda FIFO utilizzando come struttura di memorizzazione una Lista concatenata semplice
    """
    #----------------------- Classe innestata-------------------------------------------
    class _Node:
        """
        Classe che definisce un Nodo
        """
        __slots__ = '_element','_next' #elementi

        def __init__(self, element, next):

            self._element = element
            self._next = next

    #------------------------Metodi coda-------------------------------------------------

    def __init__(self):
        """
        Costruttore coda
        """
        self._head = None #testa
        self._tail = None #fine della coda
        self._size = 0 #num di elementi

    def __len__(self):
        """
        restituisce il numero di elementi all'interno della coda

        """
        return self._size

    def is_empty(self):
        """
        Restituisce True se la coda è vuota
        """
        return self._size == 0


    def first(self):
        """
        Restituisce il primo elemento presente nella coda senza eliminarlo,
        restituisce NONE se la coda è vuota
        """
        if self.is_empty():
            raise Empty('La coda è vuota')
        return self._head._element

    def enqueue(self, e):
        """
        Inserisce l'elemento 'e' in coda nella coda
        """
        newNode = self._Node(e, None)
        if self.is_empty():
            self._head = newNode #il nuovo nodo è la testa
        else: #coda non vuota, aggiungo l'elemento alla fine della coda
            self._tail._next = newNode
        self._tail = newNode #aggiornamento al rifermento
        self._size += 1

    def denqueue(self):
        """
        Rimuove l'elemento in testa alla coda (solleva l'eccezione Empty se la coda è vuota)
        """
        if self.is_empty():
            raise Empty('La coda è vuota')

        answer = self._head._element
        self._head = self._head._next #la nuova testa della coda è il riferimento al nodo successivo
        self._size -= 1

        if self.is_empty(): #se la coda diventa vuota
            self._tail = None

        return answer