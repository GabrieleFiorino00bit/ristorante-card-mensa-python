
class _DoubleLinkedBase:
    """
    Implementa una lista doppiamente concatenata
    """
    #-------------------------- Classe innestata ------------------------------
    class _Node:
        """
        Classe che definisce un nodo
        """
        __slots__ = '_element' ,'_prev' , '_next'

        def __init__(self, element: any, next, prev):
            """
            Costruttore di defaulf
            """
            self._element = element
            self._next = next
            self._prev = prev

    #------------------------- Metodi della Lista -----------------------------

    def __init__(self):
        """
        Costruttore -> implementa e inizializza i nodi sentinella
        """
        self._header = self._Node(None, None, None)
        self._trailer = self._Node(None, None, None)
        self._header._next = self._trailer
        self._trailer._prev = self._header
        self._size = 0

    def __len__(self):
        """
        Restituisce il numero di elementi all'interno della lista
        """
        return self._size

    def is_empty(self):
        """
        Restituisce TRUE se la lista non contiene elementi
        """
        return self._size == 0

    def _insert_between(self, e, predecessor, successor):
        """
        aggiunge l'elemento 'e' tra due nodi e restituisce il nuovo nodo
        """
        newNode = self._Node(e, successor, predecessor)
        predecessor._next = newNode
        successor._prev = newNode
        self._size += 1

        return newNode

    def _delete_node(self, node: _Node):
        """
        Elimina il nodo non-sentinella dalla lista e restituisce l'elemento a cui esso punta
        """
        predecessor = node._prev
        successor = node._next
        predecessor._next = successor
        successor._prev = predecessor
        self._size -= 1

        element = node._element
        node._prev = node._next = node._element = None #libera memoria
        return element
