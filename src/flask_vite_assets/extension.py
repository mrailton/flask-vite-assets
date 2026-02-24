"""Flask extension class for Flask-Vite-Assets."""

from __future__ import annotations

from flask import Flask

from flask_vite_assets.helpers import vite_asset, vite_hmr_client


class ViteAssets:
    """Flask extension that registers ``vite_asset`` and ``vite_hmr_client``
    as Jinja2 globals so they are available in every template without any
    extra imports.

    Usage — application factory pattern::

        from flask_vite_assets import ViteAssets

        vite = ViteAssets()

        def create_app():
            app = Flask(__name__)
            vite.init_app(app)
            return app

    Usage — direct initialisation::

        from flask import Flask
        from flask_vite_assets import ViteAssets

        app = Flask(__name__)
        ViteAssets(app)

    Configuration keys (all optional):

    ``VITE_DEV_SERVER``
        Base URL of the Vite dev server.  Defaults to
        ``http://localhost:5173``.  Can also be set via the environment
        variable of the same name.

    ``VITE_MANIFEST_PATH``
        Absolute path to the Vite ``manifest.json``.  Defaults to
        ``<app.static_folder>/.vite/manifest.json``.
    """

    def __init__(self, app: Flask | None = None) -> None:
        self.app = app
        if app is not None:
            self.init_app(app)

    def init_app(self, app: Flask) -> None:
        """Initialise the extension with *app*.

        Registers ``vite_asset`` and ``vite_hmr_client`` as Jinja2 globals
        so they are usable in all templates, e.g.::

            {{ vite_asset("js/main.js") }}
            {{ vite_hmr_client() }}
        """
        app.jinja_env.globals.update(
            vite_asset=vite_asset,
            vite_hmr_client=vite_hmr_client,
        )

        # Store the extension on the app so it can be retrieved via
        # current_app.extensions["vite_assets"] if needed.
        app.extensions["vite_assets"] = self

