#/usr/bin/env python3
""" Un module pour implémenter une file de priorité """

class FileDePrioriteVideErreur(Exception):
    """Exception levée lorsqu'on tente d'obtenir ou de défiler un élément d'une file vide."""
    pass

class ElementNonComparableErreur(Exception):
    """Exception levée lorsqu'un élément n'est pas comparable avec les autres éléments de la file."""
    pass

class FileDePriorite:
    """
    Implémentation d'une file de priorité.
    Une file de priorité permet d'ajouter des éléments et de les retirer
    selon un ordre défini par une fonction de clé.
    L'élément avec la priorité la plus élevée (selon la fonction de clé) est retiré en premier.
    """
    def __init__(self, elements=(), cle=lambda e: e):
        """
        Initialise la file de priorité avec des éléments et une clé.
        - `elements` : liste d'éléments à ajouter initialement à la file.
        - `cle` : fonction utilisée pour déterminer la priorité des éléments.
        """
        self.cle = cle
        self.file = []

        for element in elements:
            self.enfiler(element)  # Ajout sécurisé en vérifiant la comparabilité

    @property
    def est_vide(self):
        """Retourne True si la file est vide, False sinon."""
        return len(self.file) == 0

    def enfiler(self, element):
        """Ajoute un élément dans la file en respectant l'ordre de priorité."""
        if self.file:
            try:
                _ = self.cle(element) < self.cle(self.file[0])
            except TypeError:
                raise ElementNonComparableErreur(f"{element} ne peut être comparé à {self.file[0]}")
            except Exception as e:
                raise ElementNonComparableErreur(f"Erreur de comparaison entre {element} et {self.file[0]}: {e}")

        self.file.append(element)  
        self.file.sort(key=self.cle) 

    def defiler(self):
        """Défile l'élément le plus prioritaire et le retourne."""
        if self.est_vide:
            raise FileDePrioriteVideErreur("La file est vide")
        return self.file.pop(0)

    @property
    def element(self):
        """Retourne l'élément le plus prioritaire sans le retirer."""
        if self.est_vide:
            raise FileDePrioriteVideErreur("La file est vide")
        return self.file[0]

    def __iter__(self):
        """Permet d'itérer sur les éléments du plus prioritaire au moins prioritaire."""
        return iter(self.file)

    
    def __eq__(self, other):
        """Vérifie si deux files de priorités sont égales."""
        if not isinstance(other, FileDePriorite):
            return False
        return self.file == other.file

    def __repr__(self):
        """Représentation formelle de la file permettant de la recréer."""
        return f"FileDePriorite({self.file})"

    def __str__(self):
        """Représentation lisible de la file de priorité pour l'utilisateur."""
        return f"Éléments triés par priorité: {self.file}" if not self.est_vide else "File de priorité vide"

