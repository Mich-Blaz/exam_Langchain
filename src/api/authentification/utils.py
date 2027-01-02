import json 
from pathlib import Path
import hashlib
from datetime import datetime


PATH_DB_LOGGER=Path(__file__).parent / "data" / "db_users.json"
PATH_DB_SESSION=Path(__file__).parent / "data" / "db_session.json"


def init_db_session():
    if not PATH_DB_SESSION.exists():
        db = {"sessions":[]}
        with PATH_DB_SESSION.open("w", encoding="utf-8") as file:
            json.dump(db, file, indent=2, ensure_ascii=False)
            file.write("\n")

def init_db_users():
    if not PATH_DB_LOGGER.exists():
        db = {"users":[]}
        with PATH_DB_LOGGER.open("w", encoding="utf-8") as file:
            json.dump(db, file, indent=2, ensure_ascii=False)
            file.write("\n")

def check_user_in_db(user_id : str, pwd : str):
    if PATH_DB_LOGGER.exists():
        with PATH_DB_LOGGER.open("r", encoding="utf-8") as file:
            db = json.load(file)
        for u in db.get('users'):
            if (u.get('uid') == user_id) and (u.get('pwd')==pwd):
                return True,True
            elif (u.get('uid') == user_id) and (u.get('pwd')!=pwd):
                return True,False
        return False,False
    else:    
        init_db_users() # On pourrait imaginer une autre initialisation comme récupération autre db
        return check_user_in_db(user_id,pwd)



def create_session(user_id : str):
    init_db_session()
    datenow = datetime.now()
    timestamp = datenow.timestamp()
    session_id = hash_fct(f"{timestamp}{user_id}")
    with PATH_DB_SESSION.open("r", encoding="utf-8") as file:
        db = json.load(file)
    db['sessions'] += [{'session_id':session_id,'user_id':user_id,"created_at":datenow.strftime('%Y-%m-%d %H:%M:%SZ%z')}]
    with PATH_DB_SESSION.open("w", encoding="utf-8") as file:
        json.dump(db, file, indent=2, ensure_ascii=False)
        file.write("\n")
    return session_id


def add_user_id(user_id : str, pwd : str):
    u_exists,good_pwd = check_user_in_db(user_id,pwd)
    if u_exists:
        if good_pwd:
            return False,f"User {user_id} already exists"
        else:
            return False,f"User {user_id} already exists but wrong password, check /changepwd"
    else:
        with PATH_DB_LOGGER.open("r", encoding="utf-8") as file:
            db = json.load(file)
        db['users'] += [{"uid" : user_id , "pwd" : pwd}]
        with PATH_DB_LOGGER.open("w", encoding="utf-8") as file:
            json.dump(db, file, indent=2, ensure_ascii=False)
            file.write("\n")
        return True, f"{user_id} in db"

def change_pwd(user_id : str, pwd : str, new_pwd : str):
    u_exists,good_pwd = check_user_in_db(user_id,pwd)
    if u_exists:
        if good_pwd:
            with PATH_DB_LOGGER.open("r", encoding="utf-8") as file:
                db = json.load(file)
            users = db.get('users')
            users.remove({'uid':user_id,'pwd':pwd})
            users.append({'uid':user_id,'pwd':new_pwd})
            db['users'] = users
            with PATH_DB_LOGGER.open("w", encoding="utf-8") as file:
                json.dump(db, file, indent=2, ensure_ascii=False)
                file.write("\n")
            return True, f"Password change for {user_id}"

        else:
            return False,f"User {user_id} already exists but wrong password"
    else: 
        return False, f"User {user_id} does not exist'"
    


def hash_fct(text : str):
    textb = text.encode()
    return hashlib.sha256(textb).hexdigest()


if __name__ == "__main__":
    val,comment = add_user_id('Mich','AZERTY')
    if val:
        print(comment)
    userexists, good_pwd = check_user_in_db("Mich","AZERTY")
