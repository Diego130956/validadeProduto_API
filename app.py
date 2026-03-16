# importar biblioteca
from flask import Flask, jsonify, render_template
# importe para documentacao
from flask_pydantic_spec import FlaskPydanticSpec
import datetime
from datetime import datetime
from dateutil.relativedelta import relativedelta

# [flask routes] para listar rotas da api

# criar variavel para receber a classe Flask
app = Flask(__name__)

#   documentacao OpenAPI
spec = FlaskPydanticSpec('flask',
                         title='First API - SENAI',
                         version='1.0.0')
spec.register(app)

@app.route('/validadealunos/<valor>/<prazo>')
def validado(prazo, valor):

    prazo = int(prazo)
    hoje = (datetime.today())
    if valor == "dia":
        prazos = hoje + relativedelta(days=prazo)
    elif valor == "semanas":
        prazos = hoje + relativedelta(weeks=prazo)
    elif valor == "meses":
        prazos = hoje+relativedelta(months=prazo)
    else:
        prazos = hoje + relativedelta(year=prazo)

    dados={
        "valido_ate":prazos.strftime("%d/%m/%Y"),
        "tipo":valor,
        "quantidade":prazo,
        "hoje":hoje.strftime("%d/%m/%Y")

    }
    print(dados)


    return jsonify(dados), 200

# iniciar servidor
if __name__ == '__main__':
    app.run(debug=True)