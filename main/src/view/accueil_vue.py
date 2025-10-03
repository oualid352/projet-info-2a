from InquirerPy import prompt

from view.vue_abstraite import VueAbstraite


class AccueilVue(VueAbstraite):
    """Vue de l'accueil de l'application.

    Attributes
    ----------
    message=''
        str

    Returns
    ------
    view
        retourne la prochaine vue, celle qui est choisi par l'utilisateur de l'application
    """

    def __init__(self, message="") -> None:
        super().__init__(message)
        self.questions = [
            {
                "type": "list",
                "name": "choix",
                "message": "Faites votre choix",
                "choices": [
                    "S'inscrire",
                    "Se connecter",
                    "Quitter",
                ],
            }
        ]

    def choisir_menu(self):
        """Choix du menu suivant de l'utilisateur

        Return
        ------
        vue
            Retourne la vue choisi par l'utilisateur dans le terminal
        """
        from view.connexion_vue import ConnexionVue
        from view.inscription_vue import InscriptionVue

        answers = prompt(self.questions)

        if answers["choix"] == "Quitter":
            pass
        elif answers["choix"] == "Se connecter":
            return ConnexionVue()
        elif answers["choix"] == "S'inscrire":
            return InscriptionVue()
