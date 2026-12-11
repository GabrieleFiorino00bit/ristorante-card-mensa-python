from empty import Empty

class ArrayQueue:
    """
    implementa una coda FIFO di dimensione DEFAULT_CAPACITY utilizzando come struttura dati per la memorizzazione
    un array circolare
    """

    DEFAULT_CAPACITY = 10  #dimensione predefinita

    def __init__(self):
        """
        crea una coda vuota
        """

        self._data = [None] * ArrayQueue.DEFAULT_CAPACITY
        self._size = 0 #numero di elementi all'intero della coda
        self._front = 0 #indice del primo elemento della coda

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
        return self._data[self._front]


    def enqueue(self, e):
        """
        Inserisce l'elemento 'e' in coda nella coda
        """
        if self._size == len(self._data): #se il numero di elementi nella coda == alla dimensione della struttura dati
            self._resize(2*len(self._data)) #raddoppia la dimensione dell'array
        avail = (self._front + self._size) % len(self._data) #posizione di inserimento nuovo elemento
        self._data[avail] = e
        self._size += 1


    def dequeue(self):
        """
        Rimuove l'elemento in testa alla coda (solleva l'eccezione Empty se la coda è vuota)
        """
        if self.is_empty():
            raise Empty('La coda è vuota')
        answer = self._data[self._front]
        self._data[self._front] = None
        self._front = (self._front + 1) % len(self._data)
        self._size -= 1
        return answer

    def _resize(self, cap: int):
        """
        Ridimensiona la coda cap>=size
        """
        old = self._data
        self._data = [None] * cap  #alloca una nuova lista di dimensione -> cap
        walk = self._front
        for K in range(self._size):
            self._data[K] = old[walk]#riempie la lista nuova tenendo conto degli elementi esistenti nella vecchia
            walk = (walk + 1) % len(old)  #utilizza la dimensione della vechhia lista come modulo
        self._front = 0  #riallineamento della testa della coda (il primo elemento è nella posizione 0)



