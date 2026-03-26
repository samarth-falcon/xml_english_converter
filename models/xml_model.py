from pydantic import BaseModel

class XML(BaseModel):
    condition: str
    action: str

class XML_Embedding(BaseModel):
    rule_name: str
    rule_xml: str