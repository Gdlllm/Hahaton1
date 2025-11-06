from pydantic import BaseModel

class ComplaintIn(BaseModel):
    text: str
