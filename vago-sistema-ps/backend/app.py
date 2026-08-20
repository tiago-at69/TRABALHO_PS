from flask import Flask, jsonify, render_template
from flask_cors import CORS

from config import Config
from extensions import db
from controllers.cliente_controller import cliente_bp
from controllers.restaurante_controller import restaurante_bp
from controllers.reserva_controller import reserva_bp
from controllers.fila_controller import fila_bp
from controllers.cardapio_controller import cardapio_bp
from controllers.promocao_controller import promocao_bp
from controllers.avaliacao_controller import avaliacao_bp
from controllers.relatorio_controller import relatorio_bp

# Flask ja sabe que a pasta "templates" guarda os HTML e a pasta
# "static" guarda CSS/JS/imagens, entao nao precisa configurar nada
# alem do nome da aplicacao.
def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)
    db.init_app(app)
    CORS(app)

    app.register_blueprint(cliente_bp)
    app.register_blueprint(restaurante_bp)
    app.register_blueprint(reserva_bp)
    app.register_blueprint(fila_bp)
    app.register_blueprint(cardapio_bp)
    app.register_blueprint(promocao_bp)
    app.register_blueprint(avaliacao_bp)
    app.register_blueprint(relatorio_bp)

    # pagina inicial (frontend), fica dentro de templates/index.html
    @app.get("/")
    def index():
        return render_template("index.html")

    @app.get("/api/status")
    def status():
        return jsonify({"status": "online", "mensagem": "API do VAGO funcionando!"})

    @app.errorhandler(404)
    def not_found(_):
        return jsonify({"erro": "Rota não encontrada"}), 404

    return app

app = create_app()

if __name__ == "__main__":
    app.run(debug=app.config["DEBUG"])
