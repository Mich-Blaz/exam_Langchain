import streamlit as st 
from dotenv import load_dotenv
import requests
import os

load_dotenv()


URL_AUTH=os.getenv('URL_AUTH',"http://localhost:8000")


@st.dialog("ChangePwd")
def changepwd():
    name = st.text_input("Username",required = True)
    oldpwd = st.text_input("Old Password",required = True,type = 'password')
    newpwd = st.text_input("New Password",required = True,type = 'password')

    if st.button("Save"):
        st.rerun()

        pass

@st.dialog("AddUsersd")
def adduser():
    name = st.text_input("Username",required = True)
    pwd = st.text_input("password",required = True,type = 'password')
    if st.button("Save"):
        st.rerun()

        pass


def login(user_id,pwd) :
    try:
        body = {"user_id": user_id ,"pwd":pwd}
        r = requests.post(URL_AUTH + '/login',json = body)
        status = r.status_code
        if status == 200:
            return True , r.json()
        else:
            return False , r.json()
    except Exception as e:
        print('An error occured')
        return False , None
