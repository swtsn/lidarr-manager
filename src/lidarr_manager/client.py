from lidarr_manager import config
from lidarr_manager.artist import Artist

from pyarr import LidarrAPI

class LidarrClient():
    _real_client: LidarrAPI = None

    def __init__(self) -> None:
        hostname = f"http://{config.SERVER_HOSTNAME}:{config.LIDARR_PORT}"
        self._real_client = LidarrAPI(hostname, config._get_api_key())
        
    def get_artists(self) -> list[Artist]:
        artist_dicts = self._real_client.get_artist()
        artists = list()

        for artist_dict in artist_dicts:
            artists.append(Artist.from_dict(artist_dict))

        return artists

    def disable_monitored(self, artists: list[Artist]):
        for artist in artists:
            artist.set_monitored(False, "none")
            self._real_client.upd_artist(artist.get_json())
            print(f"Updated monitored state for {artist.name} to False")
