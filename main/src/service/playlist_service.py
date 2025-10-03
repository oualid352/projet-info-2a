from business_object.ligne_playlist import LignePlaylist
from dao.playlist_dao import PlaylistDao


class PlaylistService:
    def __init__(self):
        self.playlist_dao = PlaylistDao()

    def creer(self, id_utilisateur, id_chanson) -> LignePlaylist:
        """Crée une nouvelle playlist pour un utilisateur donné"""
        nouvelle_ligne = LignePlaylist(id_utilisateur, id_chanson)
        self.playlist_dao.creer(nouvelle_ligne)
        return nouvelle_ligne

    def afficher(self, id_utilisateur):
        """ affiche la liste de chanson de la playlist"""
        liste_id_chanson = self.playlist_dao.obtenir_id_chanson_de_playlist(id_utilisateur)
        for i in range(len(liste_id_chanson)):
            from dao.chanson_dao import ChansonDao
            chanson = ChansonDao().trouver_par_id(liste_id_chanson[i])
            print(chanson)

#    def lister_tous(self) -> list[Playlist]:
#        """Liste toutes les playlists dans la base de données"""
#        return PlaylistDao().lister_tous()

    def supprimer(self, id_utilisateur, id_chanson) -> bool:
        """Supprime une playlist de la base de données"""
        ligne_a_supprimer = LignePlaylist(id_utilisateur, id_chanson)
        return PlaylistDao().supprimer(ligne_a_supprimer)
