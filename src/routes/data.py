from fastapi import FastAPI,APIRouter,Dependes,UploadFile
import os
from helpers.config import get_settings

data_router=APIRouter(
    prefix="/api/v1/data",
    tags=["api_v1","data"]
)

@data_router.post('/upload/{project_id}')
def upload_file(project_id:str,file:UploadFile,settings=Depends(get_settings)):





