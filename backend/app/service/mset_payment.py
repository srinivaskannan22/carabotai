from google.adk.sessions import InMemorySessionService
from app.Agents.main_agent import root_agent
from google.adk.runners import Runner
from google.genai import types
from fastapi.exceptions import HTTPException

class mset_payment:
    def __init__(self):
        self.session_service =InMemorySessionService()
        self.APP_NAME = "mset_payment"
        self.runner = Runner(
                agent=root_agent,
                app_name=self.APP_NAME,
                session_service=self.session_service
            )
    async def create_session(self,session_id,user_id):
        try:
            await self.session_service.create_session(
                session_id=session_id,
                user_id=user_id,
                app_name=self.APP_NAME
            )
            return {'message':"created a session succssfully"}
        except Exception as error:
            print(error)
            raise HTTPException(status_code=400,detail={"code":"ERROR_ON_CREATE_SESSION",'details':f'error due to {error}'})

    async def delete_session(self,session_id,user_id):
        try:
            get_session=await self.session_service.get_session(session_id=session_id, user_id=user_id,app_name=self.APP_NAME)
            if not get_session:
                raise HTTPException(status_code=400,detail={"code":"ERROR_ON_DELETE_SESSION",'details':f'SESSION_DELETED'})
            await self.session_service.delete_session(
                session_id=session_id,
                user_id=user_id,
                app_name=self.APP_NAME
            )
            return {'message':'Delte a session successfully'}
        except Exception as error:
            raise HTTPException(status_code=400,detail={"code":"ERROR_ON_DELETE_SESSION",'details':f'error due to {error}'})

    async def mset_payment(self,prompt:str,session_id,user_id):
        try:   
            get_session=await self.session_service.get_session(session_id=session_id, user_id=user_id,app_name=self.APP_NAME)
            if not get_session:
                raise HTTPException(status_code=400,detail={'message':'session not created'})    
            generator = self.runner.run(
                user_id=user_id,
                new_message=types.Content(role="user", parts=[types.Part(text=prompt)]),
                session_id=session_id
            )
            
            functional_data = None

            for event in generator:
                if hasattr(event, 'content') and event.content:
                    for part in event.content.parts:
                        if hasattr(part, 'function_response') and part.function_response:
                            functional_data = part.function_response.response

                if event.is_final_response():
                    final_text = event.content.parts[0].text
                    
                    return {
                        "message": final_text,
                        "data": functional_data,
                        "author": getattr(event, 'author', 'Assistant')
                    }
        except Exception as error:
            raise HTTPException(status_code=400,detail={"code":"ERROR_ON_AGENT_MSET",'details':f'error due to {error}'}) 

    async def get_seession(self,session_id,user_id):
        try:
            get_session=await self.session_service.get_session(session_id=session_id, user_id=user_id,app_name=self.APP_NAME)
            if not get_session:
                raise HTTPException(status_code=400,detail={'message':'session not created'})
            return get_session
        except Exception as error:
            raise HTTPException(status_code=400,detail={"code":"ERROR_ON_GET_SESSION",'details':f'error due to {error}'})    




