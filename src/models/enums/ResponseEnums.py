from enum import Enum

class ResponseSignal(Enum):
    FILE_VALIDATION_SUCCESS = "File Validation Success"
    FILE_TYPE_NOT_SUPPORTED = "file type not supported"
    FILE_SIZE_EXCEEDED = "file size exceeded"
    FILE_UPLOAD_SUCCESS = "File Uploaded Successfullyyyy"
    FILE_UPLOAD_FAILED = "File Upload Failed"   
    PROCESSING_FAILD="Processing Faild"
    PROCESSING_SUCCESS="Processing Success"
