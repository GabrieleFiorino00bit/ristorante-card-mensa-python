from DoubleLinkedBase import _DoubleLinkedBase
from empty import Empty

class LinkedDeque(_DoubleLinkedBase):
    """
    Classe che implementa una coda doppia con una lista doppiamente concatenata
    """

    def first(self):
        """
        Restituisce l'elelemento in testa nella coda
        """
        if self.is_empty():
            raise Empty ('La coda è vuota')
        return self._header._next._element

    def last(self):
        """
        Restituisce l'elemento alla fine della coda
        """
        if self.is_empty():
            raise Empty ('La coda è vuota')
        return self._trailer._prev._element

    def insert_first(self, e):
        """
        Aggiunge l'elemento 'e' in testa alla coda doppia
        """
        return self._insert_between(e, self._header, self._header._next)

    def insert_last(self, e):
        """
        Aggiunge l'elelemento 'e' alla fine della coda doppia
        """
        return self._insert_between(e, self._trailer._prev, self._trailer)

    def delete_first(self):
        """
        Rimuove il primo elemento della coda doppia

        (Solleva l'eccezione Empty se è vuota)
        """
        if self.is_empty():
            raise Empty ('La coda è vuota')
        return self._delete_node(self._header._next)

    def delete_last(self):
        """
        Rimuove l'ultimo elemento della coda doppia

        (Solleva l'eccezione Empty se è vuota)
        """
        if self.is_empty():
            raise Empty ('La coda è vuota')
        return self._delete_node(self._trailer._prev)
