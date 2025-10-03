

class PlaylistUtilisateur :
        """
    Attributes
    ----------
    liste_id_chansons : list
        Une liste avec les id_chanson de l'utilisateur
    """

    def __init__(self, liste_id_chansons=[]):
        """Constructeur de l'objet Playlist."""
        self.liste_id_chanson = liste_id_chanson

    def __str__(self):
        """Permet d'afficher les informations de la playlist."""
        return f"Playlist contient les chansons {self.list_id_chanson}"

    def supprimer_une_chanson(self, numero)
        """Permet de supprimer une chanson de la playlist"""
        return self.liste_id_chanson.remove(numero)