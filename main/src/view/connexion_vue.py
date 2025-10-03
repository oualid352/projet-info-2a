from InquirerPy import prompt
from view.vue_abstraite import VueAbstraite
from service.utilisateur_service import UtilisateurService


class ConnexionVue(VueAbstraite):
    def __init__(self, message=""):
        super().__init__(message)
        self.questions = [
            {"type": "input", "name": "pseudo", "message": "Entrez votre pseudo :"},
        ]

    def afficher(self):
        self.nettoyer_console()
        print("Connexion à l'application")
        print()

    def choisir_menu(self):
        answers = prompt(self.questions)

        # On appelle le service pour trouver l'utilisateur
        utilisateur = UtilisateurService().connecter_utilisateur(answers["pseudo"])

        if utilisateur:
            print(f"Vous êtes connecté sous le pseudo {utilisateur.pseudo}")
            from view.menu_options_appli_vue import MenuOptionAppliVue
            return MenuOptionAppliVue(utilisateur)

        else:
            print("erreur de connexion")
            from view.accueil_vue import AccueilVue
            return AccueilVue()
