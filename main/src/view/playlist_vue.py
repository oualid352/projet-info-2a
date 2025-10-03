from InquirerPy import prompt
from view.vue_abstraite import VueAbstraite


class PlaylistVue(VueAbstraite):
    """Vue du menu des options de l'application pour un utilisateur"""

    def __init__(self, utilisateur, message="") -> None:
        super().__init__(message)
        self.utilisateur = utilisateur
        self.questions = [
            {
                "type": "list",
                "name": "choix",
                "message": "Quelle action souhaitez-vous effectuer ?",
                "choices": [
                    "Afficher votre playlist",
                    "Se déconnecter et quitter",
                ],
            }
        ]

    def choisir_menu(self):
        """Choix du menu suivant de l'utilisateur

        Return
        ------
        vue
            Retourne la vue choisie par l'utilisateur dans le terminal
        """
        while True:  # Utilisation d'une boucle pour rester dans le menu
            answers = prompt(self.questions)

            if answers["choix"] == "Se déconnecter et quitter":
                print("Merci d'avoir utilisé l'application")
                return None

            elif answers["choix"] == "Afficher vos chansons préférées":
                from service.playlist_service import PlaylistService
                play_service = PlaylistService()
                play_service.afficher(self.utilisateur.id_utilisateur)
