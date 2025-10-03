from InquirerPy import prompt
from view.vue_abstraite import VueAbstraite
from service.utilisateur_service import UtilisateurService


class InscriptionVue(VueAbstraite):
    def __init__(self, message=""):
        super().__init__(message)
        self.questions = [
            {
                "type": "input", 
                "name": "pseudo", 
                "message": "Entrez votre pseudo :"},
            {
                "type": "input", 
                "name": "mail", 
                "message": "Entrez votre adresse mail :"},
        ]

    def afficher(self):
        self.nettoyer_console()
        print("Inscription à l'application")
        print()

    def choisir_menu(self):

        answers = prompt(self.questions)
        # On appelle le service pour trouver l'utilisateur
        utilisateur_service = UtilisateurService()
        utilisateur = utilisateur_service.inscrire_utilisateur(answers["pseudo"], 
                                                 answers["mail"])
        from view.menu_options_appli_vue import MenuOptionAppliVue
        return MenuOptionAppliVue(utilisateur)
