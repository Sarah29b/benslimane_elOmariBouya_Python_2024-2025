#!/usr/bin/env python3
class ArbreHuffmanErreur(Exception):
    """Exception générale pour les erreurs liées à l'arbre d'Huffman."""
    pass

class DoitEtreUneFeuilleErreur(ArbreHuffmanErreur):
    """Exception levée lorsqu'une opération nécessite une feuille."""
    pass

class NeDoitPasEtreUneFeuilleErreur(ArbreHuffmanErreur):
    """Exception levée lorsqu'une opération ne doit pas être effectuée sur une feuille."""
    pass

class ArbreHuffmanIncoherentErreur(ArbreHuffmanErreur):
    """Exception levée lorsqu'un arbre d'Huffman est incohérent."""
    pass

class ArbreHuffman:
    def __init__(self, element=None, nb_occurrences=None, fils_gauche=None, fils_droit=None):
        if (element is not None and nb_occurrences is not None) and (fils_gauche is None and fils_droit is None):
            self._element = element
            self._nb_occurrences = nb_occurrences
            self._fils_gauche = None
            self._fils_droit = None
        elif (element is None and nb_occurrences is None) and (fils_gauche is not None and fils_droit is not None):
            if fils_gauche is fils_droit:
                raise ArbreHuffmanIncoherentErreur("Les fils gauche et droit ne peuvent pas être identiques.")
            self._element = None
            self._nb_occurrences = fils_gauche.nb_occurrences + fils_droit.nb_occurrences
            self._fils_gauche = fils_gauche
            self._fils_droit = fils_droit
        else:
            raise ArbreHuffmanIncoherentErreur("Mauvaise utilisation des paramètres.")

    @property
    def est_une_feuille(self):
        return self._fils_gauche is None and self._fils_droit is None

    @property
    def nb_occurrences(self):
        return self._nb_occurrences

    @property
    def element():
        if not self.est_une_feuille:
            raise DoitEtreUneFeuilleErreur("Seules les feuilles possèdent un élément.")
        return self._element

    @property
    def fils_gauche(self):
        if self.est_une_feuille:
            raise NeDoitPasEtreUneFeuilleErreur("Les feuilles n'ont pas de fils.")
        return self._fils_gauche

    @property
    def fils_droit(self):
        if self.est_une_feuille:
            raise NeDoitPasEtreUneFeuilleErreur("Les feuilles n'ont pas de fils.")
        return self._fils_droit

    def equivalent(self, autre):
        if not isinstance(autre, ArbreHuffman):
            return False
        if self.est_une_feuille and autre.est_une_feuille:
            return self.element == autre.element and self.nb_occurrences == autre.nb_occurrences
        if not self.est_une_feuille and not autre.est_une_feuille:
            return self.fils_gauche.equivalent(autre.fils_gauche) and self.fils_droit.equivalent(autre.fils_droit)
        return False
        
    def __lt__(self, autre):
        return self.nb_occurrences < autre.nb_occurrences

    def __le__(self, autre):
        return self.nb_occurrences <= autre.nb_occurrences

    def __gt__(self, autre):
        return self.nb_occurrences > autre.nb_occurrences

    def __ge__(self, autre):
        return self.nb_occurrences >= autre.nb_occurrences

    def add(self, autre):
        return ArbreHuffman(fils_gauche=self, fils_droit=autre)

    def __repr__(self):
        if self.est_une_feuille:
            return f"Feuille({self.element}, {self.nb_occurrences})"
        return f"Noeud({self.nb_occurrences}, {repr(self.fils_gauche)}, {repr(self.fils_droit)})"
