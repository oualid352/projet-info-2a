from InquirerPy import prompt
from view.vue_abstraite import VueAbstraite
from service.api_deezer_service import DeezerAPIService
from service.chanson_service import ChansonService
from service.playlist_service import PlaylistService


class ChoixChansonVue(VueAbstraite):
    """Vue pour permettre à l'utilisateur de saisir le nom d'une chanson"""

    def __init__(self, utilisateur, message="") -> None:
        super().__init__(message)
        self.utilisateur = utilisateur
        self.questions = [
            {
                "type": "input",
                "name": "nom_chanson",
                "message": "Entrez le nom d'une chanson que vous souhaitez ajouter :",
            }
        ]

    def choisir_menu(self):
        reponse = prompt(self.questions)

        nom_chanson = reponse.get("nom_chanson", "").strip()

        if not nom_chanson:
            print("Le nom de la chanson est vide, veuillez saisir un nom valide.")
            return self  # Rester dans cette vue pour permettre à l'utilisateur de réessayer

        # Utilisation de l'API Deezer pour rechercher la chanson
        api_deezer = DeezerAPIService()
        resultats = api_deezer.rechercher_chanson(nom_chanson)

        if not resultats:
            print(f"Aucune chanson trouvée pour '{nom_chanson}'. Veuillez réessayer.")
            return self  # Rester dans cette vue pour permettre à l'utilisateur de réessayer

        # Si des résultats sont trouvés
        print(f"Résultats pour '{nom_chanson}':")
        for i, resultat in enumerate(resultats, start=1):
            print(f"{i}. {resultat['title']} - {resultat['artist']['name']}")

        # Demandez à l'utilisateur de choisir un résultat
        choix = input(
            "Entrez le numéro de la chanson que vous souhaitez ajouter (ou 'q' pour quitter) : "
        )

        if choix.lower() == "q":
            return None  # Quitter

        try:
            choix = int(choix)
            if 1 <= choix <= len(resultats):
                chanson_selectionnee = resultats[choix - 1]          
                # Créez la chanson en utilisant ChansonService
                chanson_service = ChansonService()
                nouvelle_chanson = chanson_service.creer_chanson(
                    chanson_selectionnee["title"],
                    chanson_selectionnee["artist"]["name"],
                )
                print(
                    f"La chanson '{chanson_selectionnee['title']}' a été ajoutée à votre playlist {self.utilisateur.id_utilisateur}."
                )
                playlist_service = PlaylistService()
                playlist_service.creer(self.utilisateur.id_utilisateur, nouvelle_chanson.id_chanson)
            else:
                print("Numéro invalide. Veuillez choisir un numéro valide.")
                return self  # Rester dans cette vue pour permettre à l'utilisateur de réessayer
        except ValueError:
            print("Saisie invalide. Veuillez entrer un numéro valide.")
            return self  # Rester dans cette vue pour permettre à l'utilisateur de réessayer

        return self  # Revenir au menu principal
