from pathlib import Path

from dotenv import dotenv_values
from flask import Flask, Response, jsonify, request

from controllers import operation


ENV_FILE = Path(__file__).with_name(".env")
config = dotenv_values(ENV_FILE)

app = Flask(__name__)
app.config.update(
    MODE=config.get("MODE") or "development",
    DEBUG=(config.get("DEBUG") or "false").lower() in {"true", "1", "yes"},
)


def get_port() -> int:
    """Прочитать порт из .env; по умолчанию использовать 5000."""
    port = int(dotenv_values(ENV_FILE).get("PORT") or 5000)
    if not 1 <= port <= 65535:
        raise ValueError("PORT должен быть целым числом от 1 до 65535")
    return port


@app.route("/")
def server_info() -> str:
    return "My server"


@app.route("/author")
def author() -> Response:
    # Данные из примера задания; замените их на свои перед сдачей.
    return jsonify({"name": "Stas", "course": 3, "age": 21})


@app.route("/sum")
def runner() -> Response:
    a = request.args.get("a", type=int)
    b = request.args.get("b", type=int)
    return jsonify({"sum": operation(a, b)})


if __name__ == "__main__":
    app.run(debug=app.config["DEBUG"], port=get_port())
