from fastapi import FastAPI, APIRouter
import os

base_router=APIRouter(prefix='/youssef/ahmed/1414')


@base_router.get('/')
async def welcome():
    app_name=os.getenv('APP_NAME')
    app_version=os.getenv('APP_VERSION')
    return {'message':'Hello from the base router!','app_name':app_name,'app_version':app_version}

