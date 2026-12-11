from DoubleLinkedBase import _DoubleLinkedBase


class PositionalList(_DoubleLinkedBase):
    """
    Implementa una struttura dati che permette inserimenti/cancellazioni dovunque mediante l'ausilio della posizione
    (etichetta associata all'elemento) dei nodi presenti nella lista concatenata
    (Perciò, una lista posizionale è un contenitore di posizioni ciascuna delle quali memorizza un elemento)
    """
    #__------------------------- Classe innestata ----------------------------
    class Position:
        """
        Astrazione che rappresenta la posizione di un singolo elemento
        """
        def __init__(self, container, node: object):
            """
            Costruttore
            """
            self._container = container
            self._node = node

        def element(self):
            """
            Restituisce l'elemento memorizzato in questa posizione
            """
            return self._node._element

        def __eq__(self, other):
            """
            Restituisce True se 'other' è una posizione che rappresenta la stessa posizione
            """

            return type(other) is type(self) and other._node is self._node

        def __ne__(self, other):
            """
            Restituisce True se 'other' non rappresenta la stessa posizione (Contrario di __eq__)
            """

            return not (self == other) #opposto di equal (__eq__)

    #---------------------------metodi di utilità---------------------------------

    def _validate(self, p):
        """
        Restituisce la posizione del nodo e solleva l'errore appropriato se non valido
        (effettua un controlllo e ci restiusce se la posizione 'p' è valida)
        """
        if not isinstance(p, self.Position):
            raise TypeError('p deve essere di tipo Position')
        if p._container is not self:
            raise ValueError('p non appartiene a questo contenitore')
        if p._node._next is None:
            raise ValueError('p non è più valida')
        return p._node

    def _make_position(self, node):
        """
        Restituisce l'istanta Position per il nodo passato come parametro (None se il nodo è sentinella)
        """
        if node is self._header or node is self._trailer:
            return None
        else:
            return self.Position(self, node)


    #-----------------------------metodi di accesso----------------------------------
    """ Metodi che restituiscono posizioni"""
    def first(self):
        """
        Restituisce la posizione del primo elemento della lista (Cioè la prima istanza Position della lista)
         (None se è vuota)
        """
        return self._make_position(self._header._next)

    def last(self):
        """
         Restituisce la posizione dell'ultimo elemento della lista (Cioè l'ultima istanza Position della lista)
         (None se è vuota)
        """
        return self._make_position(self._trailer._prev)

    def before(self, p):
        """
        Restituisce la posizione dell'elemento della lista che
        precede immediatamente la posizione 𝑝
        """
        node = self._validate(p)
        return self._make_position(node._prev)

    def after(self, p):
        """
        Restituisce la posizione dell'elemento della lista che
        segue immediatamente la posizione 𝑝
        """
        node = self._validate(p)
        return self._make_position(node._next)

    def __iter__(self):
        """
        Genera un'interazione in avanti della lista per scorrere gli alementi
        """

        cursor = self.first()
        while cursor is not None:
            yield cursor.element() #yield restituisce l'oggetto generatore (per iterare) invece di un valore di ritorno
            cursor = self.after(cursor)

    """
    def __iter__(self):
        
        Genera un'interazione in avanti della lista per scorrere gli alementi
        

        cursor = self.first()
        while cursor is not None:
            element = cursor.element()
            cursor = self.after(cursor)

"""



    #------------------------metodi mutuatori-------------------------------
    #super() -> invoca il costruttore della classe madre (quindi con attributi e metodi associati a essa)

    def _insert_between(self, e, predecessor, successor):
        """
        Aggiunge un elemento tra due nodi esistenti e restituisce Position
        """
        node = super()._insert_between(e,predecessor,successor)
        return self._make_position(node)

    def add_first(self, e):
        """
        Aggiunge un elemento in testa alla lista e restiuisce Position
        """

        return self._insert_between(e,self._header,self._header._next)

    def add_last(self, e):
        """
        Aggiunge un elemento alla fine della lista e restituisce Position
        """
        return self._insert_between(e, self._trailer._prev, self._trailer)

    def add_before(self, p, e):
        """
        Inserisce l'elemento 'e' prima della Posizion 'p' e restituisce l'istanza Position che lo contiene
        """
        original = self._validate(p)
        return self._insert_between(e,original._prev,original)

    def add_after(self, p, e):
        """
        Inserisce l'elemento 'e' dopo la Position 'p' e restiuisce l'istanza Position che lo contiene
        """
        original = self._validate(p)
        return self._insert_between(e,original, original._next)

    def delete(self, p: object) -> object:
        """
        Rimuove dalla lista l'istanza Position 'p' e restiuisce l'elemento contenuto in essa
        """
        original = self._validate(p)
        return self._delete_node(original) #ereditato

    def replace(self,p,e):
        """
        Sostituisce l'elemento nella Position 'p' con l'elemento 'e'

        Resituisce l'elemento precedentemente contenuto in 'p'
        """
        old = self._validate(p)
        oldElement = old._element
        old._element = e
        return oldElement
