from fastapi import FastAPI,APIRouter,Depends,UploadFile,status
from fastapi.responses import JSONResponse
import os
from helpers.config import get_settings, Settings
from controllers import DataController,ProjectController,ProcessController
import aiofiles
from models import ResponseSignal 
import logging
from .schemes.data import ProcessRequest


logger=logging.getLogger('uvicorn.error')



data_router=APIRouter(
    prefix="/api/v1/data",
    tags=["api_v1","data"]
)

@data_router.post('/upload/{project_id}')
async def upload_file(project_id:str,file:UploadFile,
                                            app_settings:Settings=Depends(get_settings)):
    data_controller = DataController(app_settings=app_settings)
    is_valid, message = data_controller.validate_uploaded_file(file=file)
    if not is_valid:
        return JSONResponse(
            status_code=status.HTTP_400_BAD_REQUEST,
            content={"message": message}
        )
    project_dir_path=ProjectController().get_project_path(project_id=project_id)
    file_path,file_id=data_controller.generate_unique_filepath(
        orig_file_name=file.filename,
        project_id=project_id
    )
    try:
        async with aiofiles.open(file_path, 'wb') as f:
            while chunk := await file.read(app_settings.FILE_DEFAULT_CHUNK_SIZE):
                 await f.write(chunk)
    except Exception as e:
        logger.error(f"error while uploading file : {e}")
        return JSONResponse(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            content={"message": f"File upload failed: {str(e)}"}
        )
    return JSONResponse(
                content={
                         "message": ResponseSignal.FILE_UPLOADED_SUCCESSFULLY.value,
                         "file_id":file_id
                         
                }
            )        
@data_router.post('/process/{project_id}')
async def process_endpoint(project_id:str,process_request: ProcessRequest):

    file_id = process_request.file_id
    chunk_size = process_request.chunk_size
    overlap_size = process_request.overlap
    process_controller = ProcessController(project_id=project_id)
    file_content = process_controller.get_file_content(file_id=file_id)
    if file_content is None:
        return JSONResponse(
            status_code=status.HTTP_400_BAD_REQUEST,
            content={"message": "Unsupported file type. Only .txt and .pdf files are supported."}
        )
    file_chunks = process_controller.process_file_content(
        file_content=file_content,
        file_id=file_id,
        chunk_size=chunk_size,
        chunk_overlap=overlap_size
    )
    if file_chunks is None:
        return JSONResponse(
            status_code=status.HTTP_400_BAD_REQUEST,
            content={"message": "Failed to process file content."}
        )
    return JSONResponse(
        content={
            "message": ResponseSignal.FILE_PROCESSED_SUCCESSFULLY.value,
            "file_id": file_id,
            "chunks": [chunk.page_content for chunk in file_chunks]
        }
    )