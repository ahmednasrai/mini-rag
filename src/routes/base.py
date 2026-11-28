from fastapi import FastAPI,APIRouter,Depends
import os
from helpers.config import get_settings


base_router=APIRouter(
    prefix="/api/v1",
    tags=["api_v1"]
)
@base_router.get("/")
def welcome(app_settings=Depends(get_settings)):
    app_name=app_settings.APP_NAME
    app_version=app_settings.APP_VERSION
    app_extension=app_settings.FILE_ALLOWED_EXTENSION
    app_size=app_settings.FILE_MAX_SIZE
    return {
        "message":"hello world",
        "app_name":app_name,
        "app_version":app_version,
        "app_extension":app_extension,
        "app_size":app_size
    }
