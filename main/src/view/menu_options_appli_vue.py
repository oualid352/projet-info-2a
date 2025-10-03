from InquirerPy import prompt
from view.vue_abstraite import VueAbstraite


class MenuOptionAppliVue(VueAbstraite):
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
                    "Afficher vos chansons préférées",
                    "Ajouter une chanson",
                    "Supprimer une chanson",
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
        from view.choix_chanson_vue import ChoixChansonVue
        while True:  # Utilisation d'une boucle pour rester dans le menu
            answers = prompt(self.questions)

            if answers["choix"] == "Se déconnecter et quitter":
                print("Merci d'avoir utilisé l'application")
                return None

            elif answers["choix"] == "Afficher vos chansons préférées":
                from service.playlist_service import PlaylistService
                play_service = PlaylistService()
                play_service.afficher(self.utilisateur.id_utilisateur)
                return self
            
            elif answers["choix"] == "Ajouter une chanson":
                # Créer une instance de ChoixChansonVue et l'exécuter
                choix_chanson_vue = ChoixChansonVue(self.utilisateur)
                prochaine_vue = choix_chanson_vue.choisir_menu()
                if prochaine_vue is None:
                    return None  # L'utilisateur a choisi de quitter l'application
                return MenuOptionAppliVue(self.utilisateur)    

            elif answers["choix"] == "Supprimer une chanson":
                from service.playlist_service import PlaylistService
                play_service = PlaylistService()
                play_service.afficher(self.utilisateur.id_utilisateur)
                id_chanson_a_supprimer = input("Entrez l'id_chanson de la chanson que vous souhaitez supprimer : ")
                # Supprimer la chanson de la playlist de l'utilisateur
                play_service = PlaylistService()
                play_service.supprimer(self.utilisateur.id_utilisateur, id_chanson_a_supprimer)
                from service.chanson_service import ChansonService
                chanson_service = ChansonService()
                chanson_a_supprimer = chanson_service.trouver_chanson_par_id(id_chanson_a_supprimer)
                chanson_service.supprimer_chanson(chanson_a_supprimer)
                return self

