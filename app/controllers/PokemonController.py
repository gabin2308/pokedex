from flask import render_template, redirect, url_for, request
from app import app
import json
from app.services.PokemonService import PokemonService
from app.controllers.LoginController import reqlogged

ps = PokemonService()

class PokemonController:
        
        @app.route('/pokemon/<int:pokedex_id>', methods=['GET'])
        @reqlogged
        def pokemonView(pokedex_id):
            pokemons = ps.getPokemonsByNumber(pokedex_id)
            metadata={
                "title": pokemons[0]["Name"]
            }

            return render_template('pokemon.html', metadata=metadata, pokemons=pokemons)   
        

        @app.route('/pokemon', methods=['POST'])
        @reqlogged
        def pokemonByIndex():
            pokedex_id = int(request.form['index'])

            pokemons = ps.getPokemonsByNumber(pokedex_id)

            metadata={}
            if len(pokemons)!=1:
                metadata["title"]= "results"
            else:
                metadata["title"]= pokemons[0].name
            return render_template('pokemon.html', metadata=metadata,pokemons = pokemons)


        @app.route('/pokemon/type', methods=['GET'])
        @reqlogged
        def pokemonByType():

            ptype = request.args.get('pokemontype')

            pokemons_by_type= ps.getPokemonsByType(ptype)
            
            
            metadata={"title":ptype}

            return render_template('pokemon.html', metadata=metadata, pokemons = pokemons_by_type)