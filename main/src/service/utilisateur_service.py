from tabulate import tabulate
from business_object.utilisateur import Utilisateur
from dao.utilisateur_dao import UtilisateurDao


class UtilisateurService:
    def creer(self, pseudo, mail) -> Utilisateur:
        """Créer un utilisateur"""
        utilisateur = Utilisateur(pseudo, mail)
        UtilisateurDao().creer(utilisateur)
        return utilisateur

    def connecter_utilisateur(self, pseudo) -> Utilisateur:
        """Se connecter en tant qu'utilisateur"""
        utilisateur = UtilisateurDao().trouver_par_pseudo(pseudo)
        if not utilisateur:
            print(f"Connexion {pseudo} refusée : Pseudo déjà utilisé, veuillez choisir un autre pseudo, veuillez commencer par vous inscrire")
            from view.accueil_vue import AccueilVue
            return AccueilVue()
        else:
            print(f"Utilisateur {pseudo} connecté")
        print("*" * 100)
        return utilisateur

    def inscrire_utilisateur(self, pseudo, mail) -> Utilisateur:
        """S'inscrire en tant qu'utilisateur"""
        utilisateur = UtilisateurDao().trouver_par_pseudo(pseudo)
        if utilisateur:
            print(f"Inscription {pseudo} refusée, veuillez trouver un autre pseudo")
        else:
            print(f"Inscription réussie. Vous êtes enregistré sous le pseudo {pseudo}.")
            print("*" * 100)
            utilisateur = UtilisateurService().creer(pseudo, mail)
            return utilisateur

    def supprimer_utilisateur(self, utilisateur) -> bool:
        """Supprimer le compte d'un utilisateur"""
        return UtilisateurDao().supprimer(utilisateur)

    # def afficher_tous_utilisateurs(self) -> str:
    #     entetes = ["pseudo", "mail"]

    #     utilisateurs = UtilisateurDao().lister_tous()
    #     utilisateurs_as_list = [utilisateur.as_list() for utilisateur in utilisateurs]

    #     str_utilisateurs = "-" * 100
    #     str_utilisateurs += "\nListe des utilisateurs \n"
    #     str_utilisateurs += "-" * 100
    #     str_utilisateurs += "\n"
    #     str_utilisateurs += tabulate(
    #         tabular_data=utilisateurs_as_list,
    #         headers=entetes,
    #         tablefmt="psql",
    #         floatfmt=".2f",
    #     )
    #     str_utilisateurs += "\n"

    #     print(str_utilisateurs)

    #     return str_utilisateur
