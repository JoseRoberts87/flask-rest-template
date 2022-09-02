
from flask import Flask, request
from flask_restful import Resource, Api
from flask_restful.utils import cors
from apispec import APISpec
from apispec.ext.marshmallow import MarshmallowPlugin
from flask_apispec import marshal_with, doc, use_kwargs
from flask_apispec.views import MethodResource

from v1 import v1
from common.db import db, ma, migrate
from docs import docs
from common.types import SimpleResponseSchema, SimpleRequestSchema
from v1.v1 import ApiMainHandler
from v1.friends.friends import FriendsHandler
from v1.media.media import MediaHandler


def create_app(context_config="DevelopmentConfig"):
    print(f"Creating app with config: {context_config}")
    app: Flask = Flask(__name__)
    api: Api = Api(app, catch_all_404s=True)
    app.config.from_object(f"config.{context_config}")
    app.config["SQLALCHEMY_DATABASE_URI"] = "amazondynamodb:///?Access Key=xxx&Secret Key=xxx&Domain=amazonaws.com&Region=OREGON"
    app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

    app.config.update({
        "APISPEC_SPEC": APISpec(
            title="VizioGram",
            version="v1",
            plugins=[MarshmallowPlugin()],
            openapi_version="2.0.0"
        ),
        "APISPEC_SWAGGER_URL": "/swagger/",  # URI to access API Doc JSON
        "APISPEC_SWAGGER_UI_URL": "/swagger-ui/"  # URI to access UI of API Doc
    })

    # SWAGGER_URL: str = "/docs"
    # API_URL: str = "/static/openapi.json"
    # SWAGGERUI_BLUEPRINT: Dict = get_swaggerui_blueprint(
    #     SWAGGER_URL,
    #     API_URL,
    #     config={
    #         "app_name": "VizioGramAPI"
    #     }
    # )
    # app.register_blueprint(SWAGGERUI_BLUEPRINT, url_prefix=SWAGGER_URL)

    db.init_app(app)
    ma.init_app(app)
    migrate.init_app(app, db)
    docs.init_app(app)

    app.register_blueprint(v1.bp)

    class MainHandler(MethodResource, Resource):

        @doc(description="My First GET Awesome API.", tags=["Awesome"])
        @marshal_with(SimpleResponseSchema)
        @cors.crossdomain(origin="*")
        def get(self) -> SimpleResponseSchema:
            return {"message": "Hello World!"}

        @doc(description="My First GET Awesome API.", tags=["Awesome"])
        @use_kwargs(SimpleRequestSchema, location=("json"))
        @marshal_with(SimpleResponseSchema)  # marshalling
        def post(self, message) -> SimpleResponseSchema:
            json_data = request.get_json(force=True)

            return json_data

    api.add_resource(MainHandler, "/")
    api.add_resource(ApiMainHandler, "/api/")
    api.add_resource(FriendsHandler, "/api/friends/")
    api.add_resource(MediaHandler, "/api/media/")

    docs.register(MainHandler)
    docs.register(ApiMainHandler)
    docs.register(FriendsHandler)
    docs.register(MediaHandler)

    print(f"Created app and ready to run")

    return app


if __name__ == "__main__":
    app = create_app()
    app.run(debug=True)
