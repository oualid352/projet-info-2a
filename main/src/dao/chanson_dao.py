from dao.db_connection import DBConnection
from utils.singleton import Singleton
from business_object.chanson import Chanson
from dao.playlist_dao import PlaylistDao


class ChansonDao(metaclass=Singleton):

    def creer(self, chanson) -> bool:
        """Création d'une chanson dans la base de données

        Parameters
        ----------
        chanson : Chanson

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
                        "INSERT INTO Chanson(titre, artiste) "
                        "VALUES (%(titre)s, %(artiste)s) "
                        "RETURNING id_chanson;",
                        {
                            "titre": chanson.titre,
                            "artiste": chanson.artiste,
                        },
                    )
                    res = cursor.fetchone()
        except Exception as e:
            print(e)

        created = False
        if res:
            chanson.id_chanson = res["id_chanson"]
            created = True

        return created

    def trouver_par_id(self, id_chanson) -> Chanson:
        """Trouver une chanson par son ID

        Parameters
        ----------
        id_chanson : int
            Identifiant de la chanson que l'on souhaite trouver

        Returns
        -------
        chanson : Chanson
            Renvoie la chanson trouvée par ID
        """
        try:
            with DBConnection().connection as connection:
                with connection.cursor() as cursor:
                    cursor.execute(
                        "SELECT * "
                        "FROM Chanson "
                        "WHERE id_chanson = %(id_chanson)s;",
                        {"id_chanson": id_chanson},
                    )
                    res = cursor.fetchone()
        except Exception as e:
            print(e)
            raise

        chanson = None
        if res:
            chanson = Chanson(
                titre=res["titre"],
                artiste=res["artiste"],
                id_chanson=res["id_chanson"],
            )

        return chanson

    def lister_tous(self) -> list[Chanson]:
        """Lister toutes les chansons

        Returns
        -------
        liste_chansons : list[Chanson]
            Renvoie la liste de toutes les chansons dans la base de données
        """
        try:
            with DBConnection().connection as connection:
                with connection.cursor() as cursor:
                    cursor.execute("SELECT * FROM Chanson;")
                    res = cursor.fetchall()
        except Exception as e:
            print(e)
            raise

        liste_chansons = []

        if res:
            for row in res:
                chanson = Chanson(
                    id_chanson=row["id_chanson"],
                    titre=row["titre"],
                    artiste=row["artiste"],
                )

                liste_chansons.append(chanson)

        return liste_chansons

    def supprimer(self, chanson) -> bool:
        """Suppression d'une chanson dans la base de données

        Parameters
        ----------
        chanson : Chanson
            Chanson à supprimer de la base de données

        Returns
        -------
        bool
            True si la chanson a bien été supprimée
        """

        try:
            with DBConnection().connection as connection:
                with connection.cursor() as cursor:
                    cursor.execute(
                        "DELETE FROM Chanson " "WHERE id_chanson = %(id_chanson)s;",
                        {"id_chanson": chanson.id_chanson},
                    )
                    res = cursor.rowcount
        except Exception as e:
            print(e)
            raise

        return res > 0
