
from enum import Enum


class ResponseSignal(Enum):
    FILE_VALIDATED_SUCCESS = "File validated successfully"
    FILE_TYPE_NOT_SUPPORTED = "File type not supported"
    FILE_SIZE_EXCEEDS = "File size exceeds limit"
    FILE_UPLOADED_SUCCESSFULLY = "File uploaded successfully"
    FILE_UPLOADED_FAILURE = "File upload failed"
    FILE_PROCESSED_SUCCESSFULLY = "File processed successfully"
