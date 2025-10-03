import requests


class DeezerAPIService:
    def __init__(self):
        self.base_url = "https://api.deezer.com/"

    def rechercher_chanson(self, terme_recherche):
        """Recherche une chanson sur Deezer et renvoie les résultats"""
        url = f"{self.base_url}search?q={terme_recherche}"
        response = requests.get(url)

        if response.status_code == 200:
            data = response.json()
            return data.get("data", [])
        else:
            print("Erreur lors de la recherche sur Deezer")
            return []
