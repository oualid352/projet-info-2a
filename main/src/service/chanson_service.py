from business_object.chanson import Chanson
from dao.chanson_dao import ChansonDao


class ChansonService:
    def __init__(self):
        self.chanson_dao = ChansonDao()

    def creer_chanson(self, titre, artiste) -> Chanson:
        """Crée une nouvelle chanson"""
        nouvelle_chanson = Chanson(titre, artiste)
        try:
            self.chanson_dao.creer(nouvelle_chanson)
            return nouvelle_chanson
        except Exception as e:
            # Gérer les erreurs de création de chanson, par exemple, renvoyer un message d'erreur
            return None
        
    def trouver_chanson_par_id(self, id_chanson) -> Chanson:
        """Trouve une chanson par son ID"""
        return self.chanson_dao.trouver_par_id(id_chanson)

    def lister_toutes_chansons(self) -> list[Chanson]:
        """Liste toutes les chansons"""
        return self.chanson_dao.lister_tous()

    def supprimer_chanson(self, chanson) -> bool:
        """Supprime une chanson"""
        return self.chanson_dao.supprimer(chanson)

    # def ajouter_chanson_a_playlist(self, chanson, playlist):
    #     """Ajoute une chanson à une playlist"""
    #     pass
