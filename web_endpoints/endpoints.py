from fastapi import APIRouter,Body,File,UploadFile,Form
# from data_Validation.datavalidation import Upload_request
import os ,tempfile
from langchain import document_loaders
import pytesseract
from processing.process import process_file , query_response

router = APIRouter()



@router.post("/upload_document")
async def upload_doc(file:UploadFile=File(...)):
    filename = file.filename
    file_cnt_type = file.content_type

    extension = os.path.splitext(filename)[1]
    suffix = extension

    # Save uploaded file temporarily
    with tempfile.NamedTemporaryFile(delete=False, suffix=suffix) as tmp_file:
        tmp_file.write(await file.read())
        tmp_path = tmp_file.name
    
    uploaded_chunks = process_file(tmp_path,extension=suffix,file=file)

    return {"message":uploaded_chunks}


@router.post("/Response")
async def responseapi(query:str):

    result = await query_response(query=query)
    return result
