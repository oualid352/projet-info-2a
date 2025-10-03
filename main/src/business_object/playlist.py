class Playlist:
    """
    Attributes
    ----------
    id_utilisateur : int
        L'identifiant de l'utilisateur.
    liste_chansons : list
        Une liste avec les id_chanson de l'utilisateur
    """

    def __init__(self, id_utilisateur, liste_id_chansons=None):
        """Constructeur de l'objet Playlist."""
        self.id_utilisateur = id_utilisateur

    def __str__(self):
        """Permet d'afficher les informations de la playlist."""
        return f"Playlist de l'utilisateur {self.id_utilisateur} avec les chansons {self.list_id_chanson}"

    def get_id_utilisateur(self) -> int:
        """Retourne l'identifiant de l'utilisateur de la playlist dans une liste"""
        return [self.id_utilisateur]
