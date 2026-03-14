from pydantic import BaseModel, EmailStr

class Recipient(BaseModel):
    email: EmailStr
    subject: str
    body: str