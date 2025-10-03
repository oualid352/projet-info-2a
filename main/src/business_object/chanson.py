class Chanson:
    """
    Attributes
    ----------
    id_chanson : int
        identifiant
    titre : str
        titre de la chanson
    artiste : str
        nom de l'artiste
    """

    def __init__(self, titre, artiste, id_chanson=None):
        """Constructeur de l'objet"""
        self.id_chanson = id_chanson
        self.titre = titre
        self.artiste = artiste

    def __str__(self):
        """Permet d'afficher les informations de la chanson"""
        return f" La chanson : {self.titre} de l'artiste : {self.artiste} est enregistree sous l'id_chanson : {self.id_chanson}"

    def as_list(self) -> list[str]:
        """Retourne les attributs de la chanson dans une liste"""
        return [self.titre, self.artiste]
