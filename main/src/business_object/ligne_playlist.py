class LignePlaylist:
    """
    Attributes
    ----------
    id_utilisateur : int
        L'identifiant de l'utilisateur.
    id_chanson : int
        L'identifiant de la chanson.
    """

    def __init__(self, id_utilisateur, id_chanson):
        """Constructeur de l'objet Playlist."""
        self.id_utilisateur = id_utilisateur
        self.id_chanson = id_chanson

