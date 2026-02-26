from flask import render_template, redirect, url_for
from app import app
import json
from app.services.PokemonService import PokemonService
from app.controllers.LoginController import reqlogged

ps = PokemonService()

class IndexController:

    @app.route('/', methods=['GET'])
    @reqlogged
    def index():

        pokemon_types = ps.getPokemonTypes()

        data = {
            "pokemontypes":list(pokemon_types)
        }
        metadata = {"title": "🏠Pokedex", "pagename": "index"}
        return render_template('index.html', metadata=metadata, data=data) 