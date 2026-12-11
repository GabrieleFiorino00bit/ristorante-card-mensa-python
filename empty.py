""" Definisco la classe empy per la gestione delle eccezioni in modo appropriato su pile/code"""

class Empty(Exception):
    """
    Errore nel tentativo di accedere ad un elemento
     da un contenitore vuoto
     """
    pass

class Error(Exception):
    """
    Errore qualsiasi
    """
    pass