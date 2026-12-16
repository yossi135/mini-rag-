from .BaseController import BaseControler
from controllers import ProjectController
from langchain_community.document_loaders import TextLoader
from langchain_community.document_loaders import PyMuPDFLoader 
from langchain_text_splitters import RecursiveCharacterTextSplitter
import os 
from models import ProcessingEnum


class ProcessController(BaseControler):
    def __init__(self,project_id):
        super().__init__()

        self.project_id=project_id
        self.project_path=ProjectController().get_project_path(project_id=project_id)

    def get_file_extension(self,file_id):
        extension=os.path.splitext(file_id)[-1]
        return extension 

    def get_file_loader(self,file_id):
        file_ext=self.get_file_extension(file_id=file_id)
        file_path=os.path.join(self.project_path,file_id)

        if file_ext==ProcessingEnum.PDF.value:
            return  PyMuPDFLoader(file_path)

        if file_ext==ProcessingEnum.TXT.value:
            return  TextLoader(file_path,encoding='utf-8')

        return None  

    def get_file_content(self,file_id:str):

        loader=self.get_file_loader(file_id=file_id)
        return loader.load()

    def process_file_content(self,file_content:list,file_id:str,chunk_size:int =100, overlap_size: int =20):
        text_spliter=RecursiveCharacterTextSplitter(
            chunk_size=chunk_size,chunk_overlap=overlap_size,
            length_function=len
        )

        file_content_text=[
            rec.page_content
            for rec in file_content
        ]

        file_content_metadata=[
            rec.metadata
            for rec in file_content
        ]

        chuncks=text_spliter.create_documents(
            file_content_text,
            file_content_metadata
        )

        return chuncks