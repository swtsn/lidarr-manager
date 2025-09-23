import json

from lidarr_manager import client

import click


@click.group()
def main():
    pass


@main.group()
def artist():
    pass


@artist.command()
def list():
    lidarr_client = client.LidarrClient()
    artist_list = lidarr_client.get_artists()
    if artist_list:
        for artist in artist_list:
            click.echo(f"{artist.name}")
    else:
        click.echo("No artists found")


@artist.command()
def update():
    lidarr_client = client.LidarrClient()
    artist_list = lidarr_client.get_artists()
    # TODO: Handle errors
    lidarr_client.disable_monitored(artist_list)

