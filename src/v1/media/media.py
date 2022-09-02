from typing import Dict
import io
from flask import Blueprint, request
from flask_restful import Resource, Api
from flask_restful.utils import cors
from flask_apispec import marshal_with, doc, use_kwargs
from flask_apispec.views import MethodResource
from PIL import Image
from common.types import FileField, SecondResponseSchema, SimpleResponseSchema
from docs import docs


bp: Blueprint = Blueprint("api", __name__, url_prefix="/api")
api: Api = Api(bp, catch_all_404s=True)


def prepare_image(image, target):
    if image.mode != "RGB":
        image = image.convert("RGB")
    # return the processed image
    return image


class MediaHandler(MethodResource, Resource):

    @doc(description="My First GET Awesome API.", tags=["media"])
    @marshal_with(SecondResponseSchema)
    @cors.crossdomain(origin="*")
    def get(self) -> SecondResponseSchema:
        scheme = SecondResponseSchema()
        response = {
            "message": "this is a sample response from the '/api' endpoint in flask Container",
            "active": False,
        }

        error = scheme.validate(response)
        # print(error)

        return response

    @doc(description="My First GET Awesome API.", tags=["media"])
    @marshal_with(SimpleResponseSchema)
    @use_kwargs({"image": FileField(required=True)}, location=("files"))
    @cors.crossdomain(origin="*")
    def post(self, image):
        if request.files.get("image"):
            image = request.files["image"].read()
            image = Image.open(io.BytesIO(image))
            image = prepare_image(image, target=(224, 224))
        elif request.files.get("video"):
            pass
        else:
            pass

        return {"message": "success"}

        # Predict ! global preds, results
