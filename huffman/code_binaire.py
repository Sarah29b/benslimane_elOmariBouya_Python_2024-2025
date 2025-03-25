#!/usr/bin/env python3
from enum import Enum

class Bit(Enum):
    """Énumération représentant un bit (0 ou 1)."""
    BIT_0 = 0
    BIT_1 = 1

    def __str__(self):
        """Affichage sous forme de '0' ou '1'."""
        return str(self.value)

class AuMoinsUnBitErreur(Exception):
    """Exception levée lorsqu'on tente de supprimer tous les bits d'un CodeBinaire."""
    pass


class CodeBinaire:
    """Classe représentant un code binaire sous forme de bits BIT_0 et BIT_1."""
    
    def __init__(self, bit, *bits):
        """Initialise un code binaire avec au moins un bit."""
        if not isinstance(bit, Bit):
            raise TypeError("Le premier élément doit être de type Bit")
        for b in bits:
            if not isinstance(b, Bit):
                raise TypeError("Tous les éléments doivent être de type Bit")

        self._bits = [bit] + list(bits)

    def ajouter(self, bit):
        """Ajoute un bit à la fin du code binaire."""
        if not isinstance(bit, Bit):
            raise TypeError("L'élément ajouté doit être de type Bit")
        self._bits.append(bit)

    @property
    def bits(self):
        """Retourne les bits sous forme d'un tuple."""
        return tuple(self._bits)

    def __len__(self):
        """Retourne la longueur du code binaire."""
        return len(self._bits)

    def __add__(self, other):
        """Concatène deux codes binaires."""
        if not isinstance(other, CodeBinaire):
            raise TypeError("On ne peut concaténer qu'avec un autre CodeBinaire")
        return CodeBinaire(*self._bits, *other._bits)

    def __getitem__(self, index):
        """Retourne un bit ou un sous-code binaire en fonction de l'index."""
        if isinstance(index, slice):
            return CodeBinaire(*self._bits[index])
        if isinstance(index, int):
            return self._bits[index]
        raise TypeError("L'index doit être un entier ou un slice")

    def __setitem__(self, index, value):
        """Modifie un bit ou une partie du code binaire."""
        if isinstance(index, int):
            if not isinstance(value, Bit):
                raise TypeError("L'élément assigné doit être de type Bit")
            self._bits[index] = value
        elif isinstance(index, slice):
            if isinstance(value, CodeBinaire):
                self._bits[index] = value._bits
            elif all(isinstance(v, Bit) for v in value):
                self._bits[index] = list(value)
            else:
                raise TypeError("L'élément assigné doit être un CodeBinaire ou une liste de Bits")
        else:
            raise TypeError("L'index doit être un entier ou un slice")

    def __delitem__(self, index):
        """Supprime un bit ou une partie du code binaire."""
        if isinstance(index, int):
            if len(self._bits) == 1:
                raise AuMoinsUnBitErreur("Un code binaire doit posséder au moins un bit")
            del self._bits[index]
        elif isinstance(index, slice):
            new_bits = self._bits[:index.start]  # Ne garde que les premiers bits
            if not new_bits:  # Vérifie qu'on n'a pas supprimé tous les bits
                raise AuMoinsUnBitErreur("Un code binaire doit posséder au moins un bit")
            self._bits = new_bits
        else:
            raise TypeError("L'index doit être un entier ou un slice")

    def __iter__(self):
        """Permet d'itérer sur les bits du code binaire."""
        return iter(self._bits)

    def __eq__(self, other):
        """Vérifie si deux codes binaires sont égaux."""
        if not isinstance(other, CodeBinaire):
            return False
        return self._bits == other._bits

    def __repr__(self):
        """Représentation évaluable de l'objet."""
        return f"CodeBinaire({', '.join(f'Bit.{bit.name}' for bit in self._bits)})"

    def __str__(self):
        """Représentation sous forme d'une suite de 0 et 1."""
        return ''.join(str(bit) for bit in self._bits)


