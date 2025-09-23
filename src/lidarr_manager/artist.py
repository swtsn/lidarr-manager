from dataclasses import dataclass
from typing import Any, Self


@dataclass
class Artist:
    id_: int
    name: str
    _raw: dict[str, Any]

    @classmethod
    def from_dict(cls: Self, artist_dict: dict[str, Any]) -> Self:
        if not artist_dict.get("artistName"):
            raise ValueError(f"No artistName found for: {artist_dict}")
        if not artist_dict.get("id"):
            raise ValueError(f"No id found for: {artist_dict}")

        return cls(artist_dict.get("id"), artist_dict.get("artistName"), artist_dict)

    def set_monitored(self, monitored: bool, new_items: str) -> None:
        self._raw["monitored"] = monitored
        # TODO: Valid: all, none, ???
        self._raw["monitorNewItems"] = new_items

    def get_json(self) -> dict[str, Any]:
        return self._raw
