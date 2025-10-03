class Utilisateur:
    """
    Attributes
    ----------
    id_utilisateur : int
        identifiant
    pseudo : str
        pseudo du joueur
    mail : str
        mail du joueur
    
    """

    def __init__(self, pseudo, mail, id_utilisateur=None):
        """Constructeur de l'objet"""
        self.id_utilisateur = id_utilisateur
        self.pseudo = pseudo
        self.mail = mail

    def __str__(self):
        """Permet d'afficher les informations des utilisateurs"""
        return (
            f"Utilisateurs a pour pseudo: {self.pseudo} et son mail est : {self.mail}"
        )

    def as_list(self) -> list[str]:
        """Retourne les attributs de l'utilisateur dans une liste"""
        return [self.pseudo, self.mail]
