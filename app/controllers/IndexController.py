from flask import render_template, redirect , url_for, request 

from app import app

import json 

class IndexController:
    @app.route('/', methods=['GET'])
    def index():
        return render_template('index.html', data="data")