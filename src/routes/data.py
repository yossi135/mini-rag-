from fastapi import APIRouter,Depends,UploadFile,status
from fastapi.responses import JSONResponse 
import os 
import aiofiles 
from helpers.config import get_settings ,Settings
from controllers import DataController,ProjectController,ProcessController
from models import ResponseSignal
import logging
from .schemes.data import ProcessRequest


logger=logging.getLogger('uvicorn.error')

data_router=APIRouter(prefix='/youssef/ahmed/1414')

@data_router.post('/upload/{project_id}')
async def upload_data(project_id:str,
                      file:UploadFile,
                      settings:Settings =Depends(get_settings)):

    # validate the file properties 
    is_valid,signal=DataController().validate_uploaded_file(file=file)
    if not is_valid:
        return JSONResponse(
            status_code=status.HTTP_400_BAD_REQUEST,
            content={
              'Signal':signal,
              'Valid':is_valid
            }
        )

    project_dir_path=ProjectController().get_project_path(project_id=project_id)
    file_path,file_id=DataController().generate_unique_file_path(orig_file_name=file.filename,project_id=project_id)
    try:
     async with aiofiles.open(file_path, "wb") as f:
        while chunk := await file.read(settings.FILE_DEFAULT_CHUNK_SIZE):
             await f.write(chunk)
    except Exception as e:
               logger.error(f'error while uploading file :--> {e}')
               
               return JSONResponse(
                 status_code=status.HTTP_400_BAD_REQUEST,
                 content={
                       'Signal':signal,
                       'Valid':is_valid }
                                    )
    
    return JSONResponse(
        content={
            'Signal':ResponseSignal.FILE_UPLOAD_SUCCESS.value,
            'Valid':is_valid,
            'File_ID':file_id
        }
    )

@data_router.post('/process/{project_id}')
async def process_endpoint(project_id:str,process_request:ProcessRequest):
          file_id=process_request.file_id
          chunk_size=process_request.chunk_size
          overlap_size=process_request.overlap_size

          process_controller_opject=ProcessController(project_id=project_id)

          file_content=process_controller_opject.get_file_content(file_id=file_id)

          file_chunks=process_controller_opject.process_file_content(
               file_content=file_content,
               file_id=file_id,
               chunk_size=chunk_size,
               overlap_size=overlap_size
          )

          if file_chunks is None or len(file_chunks)==0:
               return JSONResponse(

                    status_code=status.HTTP_400_BAD_REQUEST,
                    content={

                         "signal":ResponseSignal.PROCESSING_FAILD.value
                    }
               )
          
          return {
               "Signal":ResponseSignal.PROCESSING_SUCCESS.value,
               'File_Chuncks':file_chunks
          }

