from pydantic import BaseModel, ValidationError,Field,EmailStr,SecretStr,HttpUrl,model_validator,field_validator
from uuid import UUID,uuid4
from datetime import datetime,UTC
from typing import Literal

class Blogpost(BaseModel):
    title :str = Field(min_length=10,max_length=50)
    email:EmailStr
    password : SecretStr
    confirmpassword:SecretStr
    url:HttpUrl |None=None
    author:str 
    timeposted:datetime = Field(default_factory=lambda:datetime.now(tz=UTC))
    author_id : UUID = Field(default_factory=uuid4)
    status :Literal["draft","posted","archeived"] = "draft"

    @model_validator(mode="after")
    def check_password(self)->Blogpost:
        if self.password == self.confirmpassword:
            return self
        raise ValueError("PAsswords dont match")


try:
    post = Blogpost(
        title="skdajdakdja",
        email="shiv122@gmail.com",
        password="shajkd1212@ak",
        confirmpassword="kasjhdka1@ajksj",
        author="asdhads",
        
        status="posted",
    )
except ValidationError as e:
    print(e)
