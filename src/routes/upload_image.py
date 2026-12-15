from fastapi import FastAPI , Depends, UploadFile,APIRouter
from controllers import DataController
from helpers.config import get_settings ,Settings

image_router=APIRouter(prefix='/youssef/ahmed/1414')

@image_router.post('/image')
async def upload_image(file:UploadFile,settings: Settings=Depends(get_settings)):

    is_valid,Signal=DataController().validate_uploaded_image(file=file)

    return {
        'valid':is_valid,
        'Signal':Signal
            }