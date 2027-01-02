from pathlib import Path
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

from .utils import (add_user_id,
                    check_user_in_db,
                    create_session,
                    change_pwd
                    )
                    
app = FastAPI(title="Authentification", version="0.0.1")

class UserSignupInput(BaseModel):
    user_id: str
    pwd: str

class UserChangePWDInput(BaseModel):
    user_id: str
    pwd: str
    new_pwd: str


@app.get("/health")
def healthcheck():
    return {"status":"ok"}


@app.post("/signup")
def signup(input: UserSignupInput):
    validate,comment = add_user_id(input.user_id , input.pwd)
    if validate:
        return {"result": comment}
    else:
        raise HTTPException(status_code = 403, detail = comment)

@app.post("/changepwd")
def changepwd(input: UserChangePWDInput):
    pwd_change, comment = change_pwd(input.user_id , input.pwd,input.new_pwd)
    if pwd_change:
        return {"result": comment}
    else:
        raise HTTPException(status_code = 401, detail = comment)

@app.post("/login")
def login(input: UserSignupInput):
    user_exists,good_pwd = check_user_in_db(input.user_id , input.pwd)
    if not user_exists:
        raise HTTPException(status_code = 401, detail = f"User {input.user_id} does not exists; use signup before") 
    else:
        if not good_pwd:
            raise HTTPException(status_code = 401, detail = f"User {input.user_id} exists but wrong passwordd") 
        else:
            return {"session_id":create_session(input.user_id)}
