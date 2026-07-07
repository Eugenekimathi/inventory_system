import click
import requests

API_URL = "http://127.0.0.1:5000"

@click.group()
def cli():
    """CLI tool to interact with Inventory API"""
    pass

@cli.command()
def list_items():
    """View all inventory items"""
    response = requests.get(f"{API_URL}/inventory")
    click.echo(response.json())