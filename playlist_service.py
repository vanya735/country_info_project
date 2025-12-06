# playlist_service.py
# ===== Клас PlaylistService =====
class PlaylistService:
    def __init__(self):
        # Словник: Настрій/Жанр → Посилання на плейлист
        self.playlists = {
            "Chill/Relax": "https://open.spotify.com/playlist/37i9dQZF1DX4WYpdgoIcn6",
            "Energy/Party": "https://open.spotify.com/playlist/37i9dQZF1DXa2EiKmMLhFD",
            "Road Trip Classics": "https://open.spotify.com/playlist/37i9dQZF1DX5wgKYQVRARv",
            "Hip-Hop": "https://open.spotify.com/playlist/37i9dQZF1DX0XUsuxWHRQd",
            "Lo-Fi": "https://open.spotify.com/playlist/37i9dQZF1DX8Uebhn9wzrS",
            "Pop Hits": "https://open.spotify.com/playlist/37i9dQZF1DWUa8ZRTfalHk"
        }

    def get_playlist(self, mood):
        """
        Повертає посилання на плейлист за назвою (mood).
        Якщо нема — повертає None.
        """
        return self.playlists.get(mood, None)
