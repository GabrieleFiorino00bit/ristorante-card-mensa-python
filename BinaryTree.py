from Tree import Tree

class BinaryTree(Tree):
    """
    Classe base astratta che rappresenta la struttura di un albero binario
    """
    #------------------------- metodi astratti addizionali ---------------------------
    def left(self, p):
        """
        Restituisce una Position che rappresenta il figlio sinistro di 'p'
        (None se non esiste)
        """
        raise NotImplementedError('Deve essere implementato dalla sottoclasse')

    def right(self, p):
        """
        Restituisce una Position che rappresenta il figlio destro di 'p'
        (None se non esiste)
        """
        raise NotImplementedError('Deve essere implementato dalla sottoclasse')



    #------------------- Metodi cocreti implementati in questa classe ----------------------
    def sibling(self, p):
        """
        Restituisce una Posizion che rappresenta il fratello di 'p' (None se 'p' non ha fratelli)
        """
        parent = self.parent(p) #partent() -> restituisce il genitore di 'p'
        if parent is None: #se siamo alla radice, non abbiamo figli
            return None
        else: #non siamo alla radice
            if p == self.left(parent):
                return self.right(parent) #None se non esiste
            else:
                return self.left(parent) #None se non esiste


    def children(self,p):
        """
        Restituisce un contenitore iterabile con i figli della posizione 'p'
        """
        if self.left(p) is not None:
            yield self.left(p)
        if self.right(p) is not None:
            yield self.right(p)

    #------------------------ metodi di attraversamento -----------------------------

    def inorder(self):
        """
        Attraversamento in ordine
        Genera un'iterazione in ordine delle posizioni nell'albero
        """
        if not self.is_empty():
            for p in self.children(self.root()):
                yield p


    def _subtree_inorder(self,p):
        """
        Genera un interazione in ordine delle posizioni nel sottoalbero con radice 'p'
        """
        if self.left(p) is not None: #se esiste il figlio sinistro di 'p'
            for other in self._subtree_inorder(self.left(p)): #attraversa il suo sottoalbero
                yield other
        yield p #visita 'p' tre i suoi sottoalberi

        if self.right(p) is not None:
            for other in self._subtree_inorder(self.right(p)): #se esiste il figlio destro di 'p' attraversa il suo sottoalber
                yield other

    def positions(self):
        """
        Restituisce un contenitore iterabile con tutte le posizioni dell'albero
        """
        return self.inorder()

