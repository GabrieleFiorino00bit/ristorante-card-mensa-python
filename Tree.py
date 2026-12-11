""" Classe che definisce l'ADT albero"""
from LinkedQueue import LinkedQueue


class Tree:
    """ Classe che definisce l'ADT albero, più dettagliatamente la struttura base di un generico albero"""

    #---------------------- Classe innestata ----------------------------
    class Position:
        """
        astazione che rappresenta la posizione di un elemento
        """
        def element(self):
            """
            Restituisce l'elemento che Position contiene
            """
            raise NotImplementedError('Deve essere implementato dalla sottoclasse')

        def __eq__(self, other):
            """
            Restituisce True se 'other' Position è rappresenta la stessa posizione
            """
            raise NotImplementedError('Deve essere implementato dalla sottoclasse')

        def __ne__(self, other):
            """
            Restituisce True se 'other' non rappresenta la stessa posizione
            """
            return not (self == other)

    #------------- Metodi Tree -> metodi astratti che la sottoclasse concreta deve supportare --------------------
    def root(self):
        """
        Restituisce l'istanza Position che rappresenta la radice dell'albero
        (NONE se è vuoto)
        """
        raise NotImplementedError('Deve essere implementato dalla sottoclasse')

    def parent(self, p):
        """
        Restituisce l'istanza di Position che rappresenta il genitore di 'p'
        (NONE se 'p' è la root)
        """
        raise NotImplementedError('Deve essere implementato dalla sottoclasse')

    def num_children(self, p):
        """
        Restituisce il numero di figli di 'p'
        """
        raise NotImplementedError('Deve essere implementato dalla sottoclasse')
    def children(self, p):
        """
        Restituisce un contenitore iterabile con i figli di 'p'
        """
        raise NotImplementedError('Deve essere implementato dalla sottoclasse')

    def __len__(self):
        """
        Restituisce il numero di elementi presenti nell'albero
        """
        raise NotImplementedError('Deve essere implementato dalla sottoclasse')

    #------------- Metodi concreti implementati in questa classe -----------------

    def is_root(self, p):
        """
        Restituisce True se la Position 'p' è la root
        """
        return self.root() == p

    def is_leaf(self, p):
        """
        Restituisce True se la Position 'p' non ha figli
        """
        return self.num_children(p) == 0

    def is_empty(self):
        """
        Restituisce True se L'albero è vuoto (non contiene elementi)
        """
        return len(self) == 0

    def __iter__(self):
        """
        Restituisce un iteratore che scandisce gli elementi di tutti i nodi componenti l'albero
        """
        for p in self.positions():
            yield p.element() #restiuisce l'elemento

    def preorder(self):
        """
        Attraversamento pre-order:
        Genera un'interazine preordinata delle posizioni nell'albero
        """
        if not self.is_empty():
            for p in self._subtree_preorder(self.root()): #inizia la ricorsione
                yield p

    def _subtree_preorder(self, p):
        """
        Genera un'interazione preordinata delle posizioni nel sotto_albero con radice 'p'
        """
        yield p #visiona p prima dei suoi sotto alberi
        for c in self.children(p): #per ogni figlio di 'c'
            for other in  self._subtree_preorder(c): #effettua il pre-ordine dei sottoalberi di c
                yield other #restituisce la posizione

    def positions(self):
        """
        Restituisce un contenitore iterabile con tutte le posizioni dei nodi dell'albero
        """
        return self.preorder()

    def postorder(self):
        """
        Attraversamento postorder:
        Genera un'interazione post ordinata delle posizioni nell'abero
        """
        if not self.is_empty():
            for p in self._subtree_postorder(self.root()): #inizia la ricorsione
                yield p

    def _subtree_postorder(self, p):
        """
        Genera un'interazione post-ordinata delle posizioni nel sotto_albero con radice 'p'
        """
        for c in self.children(p): #per ogni figlio 'c'
            for other in self._subtree_postorder(c): #effettua il post-ordine dei sottoalberi in 'c'
                yield other
        yield p #visita 'p' dopo i suoi sotto alberi

    """
    def positions(self):
        
        Restituisce un contenitore iterabile con tutte le posizioni dei nodi dell'albero
        
        return self.postorder()
        
        """

    def breathfirtst(self):
        """
        Attraversamento in ampiezza:
        Genera un'interazione in ampiezza delle posizioni dell'albero
        """
        if not self.is_empty():
            fringe = LinkedQueue()      #posizioni ancora note ma non restituite
            fringe.enqueue(self.root()) #si inizia con la radice
            while not fringe.is_empty():
                p = fringe.denqueue()   #rimuove dall'inizio della coda
                yield p                 #restituisce la posizione
                for c in self.children(p):
                    fringe.enqueue(c)   #aggiunge il figlio alla fine della coda