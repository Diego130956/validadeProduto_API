from flask import Flask, jsonify
import datetime

app = Flask(__name__)


@app.route('/')
def validade_produto():
