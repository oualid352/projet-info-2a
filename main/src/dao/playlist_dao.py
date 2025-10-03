from dao.db_connection import DBConnection
from utils.singleton import Singleton


class PlaylistDao(metaclass=Singleton):

    def creer(self, ligneplaylist) -> bool:
        """Création d'une playlist dans la base de données

        Parameters
        ----------
        ligneplaylist : LignePlaylist

        Returns
        -------
        created : bool
            True si la création est un succès
            False sinon
        """

        res = None

        try:
            with DBConnection().connection as connection:
                with connection.cursor() as cursor:
                    cursor.execute(
                        "INSERT INTO Playlist(id_utilisateur,id_chanson) "
                        "VALUES (%(id_utilisateur)s, %(id_chanson)s) ",
                        {
                            "id_utilisateur": ligneplaylist.id_utilisateur,
                            "id_chanson": ligneplaylist.id_chanson,
                        },
                    )
        except Exception as e:
            print(e)

        created = False
        if res:
            created = True

        return created
    
    def obtenir_id_chanson_de_playlist(self, id_utilisateur) -> list:
        """Lister toutes les chansons de la playlist d'un utilisateur

        Returns
        -------
        liste_id_chanson : list[id_chanson]
            Renvoie la liste de toutes les id_chansons de id_utilisateur dans la bdd
        """
        try:
            with DBConnection().connection as connection:
                with connection.cursor() as cursor:
                    cursor.execute("SELECT id_chanson FROM Playlist "
                                   "WHERE id_utilisateur = %(id_utilisateur)s;",
                                   {"id_utilisateur": id_utilisateur}
                                   )
                    res = cursor.fetchall()
        except Exception as e:
            print(e)
            raise
        
        liste_id_chanson = []

        if res:
            for row in res:
                id_chanson = row["id_chanson"]
                liste_id_chanson.append(id_chanson)
        return liste_id_chanson

    def supprimer(self, ligneplaylist) -> bool:
        """Suppression d'une playlist dans la base de données

        Parameters
        ----------
        ligneplaylist : LignePlaylist
            couple à supprimer de la base de données

        Returns
        -------
        bool
            True si la chanson a bien été supprimée de la playlist
        """

        try:
            with DBConnection().connection as connection:
                with connection.cursor() as cursor:
                    cursor.execute(
                        "DELETE FROM Playlist " 
                        "WHERE id_chanson = %(id_chanson)s;",
                        {"id_chanson": ligneplaylist.id_chanson},
                    )
                    res = cursor.rowcount
        except Exception as e:
            print(e)
            raise

        return res > 0

#    def trouver_chansons_par_id_utilisateur(self, id_utilsateur) -> Playlist:
#        """Trouver une playlist correspondant a un utilisateur
#
#        Parameters
#        ----------
#        id_utilisateur : int
#            Identifiant de la playlist que l'on souhaite trouver
#
    #     Returns
    #     -------
    #     playlist : Playlist
    #         Renvoie la playlist trouvée par ID
    #     """
    #     try:
    #         with DBConnection().connection as connection:
    #             with connection.cursor() as cursor:
    #                 cursor.execute(
    #                     "SELECT * "
    #                     "FROM Playlist "
    #                     "WHERE id_utilisateur = %(id_utilisateur)s;",
    #                     {"id_utilisateur": id_utilisateur},
    #                 )
    #                 res = cursor.fetchone()
    #     except Exception as e:
    #         print(e)
    #         raise

    #     playlist = None
    #     if res:
    #         playlist = Playlist(
    #             id_utilisateur=res["id_utilisateur"],
    #         )

    #     return playlist

    # def lister_tous(self) -> list[Playlist]:
    #     """Lister toutes les playlists

    #     Returns
    #     -------
    #     liste_playlists : list[Playlist]
    #         Renvoie la liste de toutes les playlists dans la base de données
    #     """
    #     try:
    #         with DBConnection().connection as connection:
    #             with connection.cursor() as cursor:
    #                 cursor.execute("SELECT * FROM Playlist;")
    #                 res = cursor.fetchall()
    #     except Exception as e:
    #         print(e)
    #         raise

    #     liste_playlists = []

    #     if res:
    #         for row in res:
    #             playlist = Playlist(
    #                 id_utilisateur=row["id_utilisateur"],
    #                 id_chanson=row["id_chanson"],
    #             )

    #             liste_playlists.append(playlist)

    #     return liste_playlists