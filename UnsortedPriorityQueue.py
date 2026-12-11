from empty import Empty
from PriorityQueueBase import PriorityQueueBase
from PositionalList import PositionalList

class UnsortedPriorityQueue(PriorityQueueBase):
    """
    Classe che definisce una coda con priorità min-oriented implementata con una lista non ordinata
    """
    def __init__(self):
        """
        Costruttore -> Crea una coda prioritaria vuota
        """
        self._data = PositionalList()

    def __len__(self):
        """
        Restituisce il num di elementi presenti nella coda prio
        """
        return len(self._data)

    def add(self, key, value):
        """
        Aggiunge una coppia key-value (cioe un _Item)
        """
        self._data.add_last(self._Item(key,value)) #alla fine della Lista Posizionale

    def _find_min(self):
        """
        Restituisce la Position dell'item con chiave minina (Priorità massima)
        """
        if self.is_empty():
            raise Empty('La coda prioritaria è vuota')
        small = self._data.first()
        walk = self._data.after(small)
        while walk is not None:
            if walk.element() < small.element():
                small = walk
            walk = self._data.after(walk)
        return small

    def min(self):
        """
        Restituisce (senza rimuovere) la tupla KEY-VALUE con chiave minima
        """
        p = self._find_min()
        item = p.element()
        return (item._key, item._value)

    def remove_min(self):
        """
        Restituisce e rimuove la tupla KEY-VALUE con chiave minima
        """
        p = self._find_min()
        item = self._data.delete(p)
        return (item._key, item._value)
