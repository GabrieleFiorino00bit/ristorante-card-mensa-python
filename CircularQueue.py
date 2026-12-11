from empty import Empty

class CircularQueue:
    """
    Implementa una coda utilizzando come struttura per la memorizzazione una Lista concatenata circolare
    """
    #--------------------- Classe innestata --------------------------
    class _Node:
        """
        Classe che implementa un nodo
        """
        __slots__ = '_element', '_next' #per una migliore gestione della memoria

        def __init__(self, element, next):

            self._element = element
            self._next = next

    #--------------------- Metodi coda circolare ------------------------

    def __init__(self):
        """
        Costruttore coda circolare
        """
        self._tail = None
        self._size = 0

    def __len__(self):
        """
        Restituisce il numero di elementi all'interno della coda
        """
        return self._size

    def is_empty(self):
        """
        Restituisce True se la coda è vuota
        """
        return self._size == 0

    def first(self):
        """
        Restituisce il primo elemento della coda, solleva l'eccezione Empty se la coda è vuota
        """
        if self.is_empty():
            raise Empty('La coda è vuota')
        head = self._tail._next #la testa sarà SEMPRE il riferimento al nodo successivo della coda (da qui il nome circolare)
        return head._element

    def dequeue(self):
        """
        Restituisce ed elimina il primo elemento della coda (la testa)
        (Solleva l'eccezione Empty se la coda è vuota)
        """
        if self.is_empty():
            raise Empty ('La coda è vuota')
        oldhead = self._tail._next #rifermento alla testa della coda
        if self._size == 1: #se era l'unico elemento nella coda, essa diventa vuota
            self._tail = None
        else:
            self._tail._next = oldhead._next #la nuova testa è il riferimento della vecchia testa al nodo successivo a essa
        self._size -= 1
        return oldhead._element

    def enqueue(self, e):
        """
        Inserisce un nuovo elemento alla fine della coda
        """
        newNode = self._Node(e, None)

        if self.is_empty(): #se la coda è vuota
            newNode._next = newNode #inizializzazione circolare
        else: #se la coda non è vuota
            newNode._next = self._tail._next #riferimento alla testa assegnato al nuovo nodo
            self._tail._next = newNode
        self._tail = newNode #il nuovo nodo diventa tail
        self._size += 1

    def rotate(self):
        """
        Ruota l'elemento frontale sul retro della coda
        """
        if self._size > 0:
            self._tail = self._tail._next #shift di un posto


