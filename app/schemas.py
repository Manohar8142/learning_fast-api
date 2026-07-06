from pydantic import BaseModel
# title str, content str
class Post(BaseModel):
    title: str
    content: str
    published : bool = True #This is default value - called as optional field

class PostBase(BaseModel):
    title: str
    content: str
    published : bool = True #This is default value - called as optional field

class PostCreate(PostBase):
    pass


class PostUpdate(PostBase):
    pass
