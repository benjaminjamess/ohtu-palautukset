from uuid import uuid4

from flask import Flask, redirect, render_template, request, session

from peli_tehdas import luo_peli
from tuomari import Tuomari


_games = {}


def create_app(test_config=None):
    app = Flask(__name__)
    app.config.from_mapping(
        SECRET_KEY="kivi-paperi-sakset-dev",
    )
    if test_config:
        app.config.update(test_config)

    def _game():
        game_id = session.get("game_id")
        return _games.get(game_id)

    @app.route("/", methods=["GET"])
    def index():
        game = _game()
        mode = session.get("mode")
        return render_template(
            "index.html",
            game=game,
            mode=mode,
            error=request.args.get("error"),
        )

    @app.route("/start", methods=["POST"])
    def start():
        mode = request.form.get("mode")
        if mode not in ("a", "b", "c"):
            return redirect("/?error=Valitse+pelimuoto")

        game_id = str(uuid4())
        game = luo_peli(mode)
        _games[game_id] = {
            "game": game,
            "tuomari": Tuomari(),
            "rounds": 0,
        }
        session["game_id"] = game_id
        session["mode"] = mode
        return redirect("/")

    @app.route("/move", methods=["POST"])
    def move():
        game_state = _game()
        if game_state is None:
            return redirect("/")

        tuomari = game_state["tuomari"]
        if tuomari.voittaja is not None:
            return redirect("/")

        first_move = request.form.get("first_move", "").strip().lower()
        game = game_state["game"]

        if not game._onko_ok_siirto(first_move):
            return redirect("/?error=Valitse+kivi,+paperi+tai+sakset")

        mode = session.get("mode")
        if mode == "a":
            second_move = request.form.get("second_move", "").strip().lower()
            if not game._onko_ok_siirto(second_move):
                return redirect("/?error=Toinen+pelaaja:+valitse+kivi,+paperi+tai+sakset")
        else:
            second_move = game._toisen_siirto(first_move)

        tuomari.kirjaa_siirto(first_move, second_move)
        game_state["rounds"] += 1

        return render_template(
            "index.html",
            game=game_state,
            mode=mode,
            last_round={
                "first": first_move,
                "second": second_move,
            },
            error=None,
        )

    @app.route("/reset", methods=["POST"])
    def reset():
        game_id = session.pop("game_id", None)
        session.pop("mode", None)
        if game_id:
            _games.pop(game_id, None)
        return redirect("/")

    return app


app = create_app()
