from pydantic import BaseModel
from typing import Optional,List,Dict,Any

class ErrorDetail(BaseModel):
    code: str
    details: str

class msetsuccessrespone(BaseModel):
    success: bool
    status_code: int
    message: str
    data: Optional[Any] = None
    error: Optional[ErrorDetail] = None

class mseterrorrespone(BaseModel):
    success: bool
    status_code: int
    message: str
    data: Optional[Any] = None
    error: Optional[ErrorDetail] = None