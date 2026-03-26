from fastapi import APIRouter
from models import xml_model
from utils import connection

xml_router = APIRouter()

@xml_router.post("/generalXML")
def generate_medical_xml(xml: xml_model.XML):
    """
    The following api is used to generate the xml file
    with the help of LLM on the basis of user input.
    
    INPUT:\n
    condition: "some condition in text" \n
    action: "some action in text"
    
    OUTPUT:\n
    A generated xml data. 
    """

@xml_router.post("/insert_embedding")
def insert_xml_embeddings(embedding_model: xml_model.XML_Embedding):
    """
    The following api is used to directly carry out following steps:
        1) Preparing the english from the xml.
        2) Preparing the embeddings of the english.
        3) Saving the embeddings in pgvector database.
    
    INPUT:\n
        rule_name: "specific name of the rule"
        rule_xml: "specific xml"
        
    OUTPUT:\n
        save_status_code: "status code for saving the data"
        rule_english: " converted english from xml"
    """
        

    