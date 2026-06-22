from fastapi import FastAPI
from pydantic import BaseModel
from passlib.context import CryptContext
import random

app = FastAPI()

pwd = CryptContext(
    schemes=["bcrypt"],
    deprecated="auto"
)

database = []
otp_store = {}


class User(BaseModel):
    username: str
    password: str


class ForgotPassword(BaseModel):
    username: str


class ResetPassword(BaseModel):
    username: str
    otp: int
    new_password: str


@app.post("/register")
def register(user: User):

    hashed_password = pwd.hash(
        user.password
    )

    database.append(
        {
            "username": user.username,
            "password": hashed_password
        }
    )

    return {
        "message": "User Registered"
    }


@app.post("/forgot-password")
def forgot_password(data: ForgotPassword):

    otp = random.randint(
        1000,
        9999
    )

    otp_store[data.username] = otp

    return {
        "otp": otp
    }


@app.post("/reset-password")
def reset_password(data: ResetPassword):

    if otp_store.get(data.username) == data.otp:

        for user in database:

            if user["username"] == data.username:

                user["password"] = pwd.hash(
                    data.new_password
                )

                return {
                    "message": "Password Reset Successful"
                }

    return {
        "message": "Invalid OTP"
    }