from fastapi import status,HTTPException
from fastapi import APIRouter
from app.service.mset_payment import mset_payment
from app.core.dto import msetsuccessrespone,mseterrorrespone
from fastapi.responses import JSONResponse

router=APIRouter(prefix='/v1/chat',tags=['Agents'])
mset_pa=mset_payment()
@router.get('/create_session',status_code=status.HTTP_201_CREATED)
async def create_session(session_id:str,user_id:str):
    try:
        response=await mset_pa.create_session(session_id=session_id,user_id=user_id)
        return msetsuccessrespone(success=True,status_code=200,message="SUCESS_ON_CREATE_SESSION",data=response,error=None)
    except HTTPException as http_error:
        error_responses=mseterrorrespone(success=False,status_code=400,message="ERROR_ON_CREATE_SESSION",data=None,error={"code":http_error.detail.get('code'),'details':http_error.detail.get('details')})
        return JSONResponse(status_code=http_error.status_code,content=error_responses.dict())
    except Exception as error:
        error_responses=mseterrorrespone(success=False,status_code=400,message="ERROR_ON_CREATE_SESSION",data=None,error={"code":"INTERNAL_SERVER_ERROR",'details':str(error)})
        return JSONResponse(status_code=http_error.status_code,content=error_responses.dict())

@router.delete('/delete_session',status_code=status.HTTP_200_OK)
async def delete_session(session_id:str,user_id:str):
    try:
        response=await mset_pa.delete_session(session_id=session_id,user_id=user_id)
        return msetsuccessrespone(success=True,status_code=200,message="SUCESS_ON_CREATE_SESSION",data=response,error=None)
    except HTTPException as http_error:
        error_responses=mseterrorrespone(success=False,status_code=400,message="ERROR_ON_DELETE_SESSION",data=None,error={"code":http_error.detail.get('code'),'details':http_error.detail.get('details')})
        return JSONResponse(status_code=http_error.status_code,content=error_responses.dict())
    except Exception as error:
        error_responses=mseterrorrespone(success=False,status_code=400,message="ERROR_ON_DELETE_SESSION",data=None,error={"code":"INTERNAL_SERVER_ERROR",'details':str(error)})
        return JSONResponse(status_code=http_error.status_code,content=error_responses.dict())

@router.get('/chat/{user_id}/{session_id}',status_code=status.HTTP_200_OK)
async def chat_session(session_id:str,user_id,prompt:str):
    try:
        response=await mset_pa.mset_payment(prompt=prompt,session_id=session_id,user_id=user_id)
        return msetsuccessrespone(success=True,status_code=200,message="SUCESS_ON_CREATE_SESSION",data=response,error=None)
    except HTTPException as http_error:
        error_responses=mseterrorrespone(success=False,status_code=400,message="ERROR_ON_MSET_PAYMENT",data=None,error={"code":http_error.detail.get('code'),'details':http_error.detail.get('details')})
        return JSONResponse(status_code=http_error.status_code,content=error_responses.dict())
    except Exception as error:
        error_responses=mseterrorrespone(success=False,status_code=400,message="ERROR_ON_MSET_PAYMENT",data=None,error={"code":"INTERNAL_SERVER_ERROR",'details':str(error)})
        return JSONResponse(status_code=http_error.status_code,content=error_responses.dict())