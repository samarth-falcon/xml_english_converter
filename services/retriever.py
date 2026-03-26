# The following script is used to call he Claude Model to create embeddings and retrieve top 3 best matches.
import voyageai
import os, logging
from anthropic import Anthropic
from prompt import XML_TO_ENGLISH
# from utils.connection import connect_db
from dotenv import load_dotenv, find_dotenv

env_path = find_dotenv()
load_dotenv(env_path)
CLAUDE_API_KEY = os.getenv("claude_api_key")
EMBEDDING_MODEL = os.getenv("embedding_model")
CLAUDE_MODEL = os.getenv("claude_model")

def xml_to_english(xml_file):
    """
    The following function is used to prepare
    the english from the input xml file with the
    help of Claude model api.
    """
    client = Anthropic(api_key = CLAUDE_API_KEY)
    system_prompt = "Translate CodeEffects XML rules into clear, structured English."
    xml_to_english_prompt = XML_TO_ENGLISH.format(XML = xml_file)
    messages = [
        {"role": "system", "content": system_prompt},
        {"role": "user", "content": xml_to_english_prompt}
    ]
    response = client.messages.create(
        model = CLAUDE_MODEL,
        max_tokens = 500,
        messages = messages
    )
    print(response)


def save_embeddings(rule_name,rule_xml,xml_english):
    """
    The following function will be used to carry out 
    following steps:
    1) Convert the xml to proper english with Condition and Action
    2) Prepare the Claude Embeddings of the english of size 1024.
    3) Save the same in the postgres database.
    """
    vo = voyageai.Client(api_key = CLAUDE_API_KEY)
    claude_embeddings = vo.embed(
        xml_english,
        model = EMBEDDING_MODEL,
        input_type = "document"
    )
    connect_database = connect_db()
    if connect_database:
        embeddings_insert_query = """
            INSERT INTO xml_embeddings (rule_name, rule_xml, embeddings)
            VALUES (%s, %s, %s)
        """
        table_data = (rule_name, rule_xml, xml_english, claude_embeddings)
        cur = connect_database.cursor()
        try:
            cur.execute(embeddings_insert_query, table_data)
            connect_database.commit()
            cur.close()
            return {"Message": "Data Inserted", "status_code": 200}
        except Exception as e:
            logging.warning(f"Unable to insert embeddings data")
            return {"Message": "Insertion failed", "status_code": 404}
    else:
        return {"Message": "Unable to connect to database", "status_code": 500}    
                
def retrieve_best_match():
    """
    The following function is used to carry out following steps:
    1) Call the pgvector query to fetch the top 3 best matches
    to the input embedding .
    """


test_xml = """
<?xml version="1.0" encoding="utf-8"?><codeeffects xmlns="https://codeeffects.com/schemas/rule/41" xmlns:ui="https://codeeffects.com/schemas/ui/4"><rule id="0d50a4a1-3c89-4e12-bfed-f98f12617835" webrule="5.0.52.4" utc="2025-07-16T19:33:11.9127" type="COGS.Models.ProcedureEncounter, COGS, Version=2.3.3.3, Culture=neutral, PublicKeyToken=null" eval="false"><name>PF-MIN-INT20031</name><description>Omitted CPT Code</description><definition><if><clause><and><and ui:block="true"><condition type="startsWith" stringComparison="OrdinalIgnoreCase"><property name="Procedure.Code" /><value>99</value></condition><condition type="notEqual" stringComparison="OrdinalIgnoreCase"><property name="Procedure.Code" /><value>99024</value></condition></and><rule id="c7e0cf34-2aac-4175-8a17-300b3cebc3ad" operator="exists"><property name="Encounter.AllDXs" /></rule><rule id="d8be8db7-e7cb-417d-a890-0c5d9ae89744" operator="doesNotExist"><property name="Encounter.PRX" /></rule></and></clause><then><method name="SetOutputByPotentialProcedureCode"><value>PF-MIN-INT20031</value><value type="System.Int32">5</value><value type="System.Int32">15853</value><value>Omitted</value></method></then></if></definition><format><lines /></format></rule><rule id="c7e0cf34-2aac-4175-8a17-300b3cebc3ad" webrule="5.0.52.4" utc="2025-07-16T19:33:11.9127" type="COGS.Models.Diagnosis, COGS, Version=2.3.3.3, Culture=neutral, PublicKeyToken=null" eval="true"><definition><condition type="equal" stringComparison="OrdinalIgnoreCase"><property name="Code" /><value>Z48.02</value></condition></definition><format><lines /></format></rule><rule id="d8be8db7-e7cb-417d-a890-0c5d9ae89744" webrule="5.0.52.4" utc="2025-07-16T19:33:11.9127" type="COGS.Models.Procedure, COGS, Version=2.3.3.3, Culture=neutral, PublicKeyToken=null" eval="true"><definition><or><condition type="equal" stringComparison="OrdinalIgnoreCase"><property name="Code" /><value>15853</value></condition><condition type="equal" stringComparison="OrdinalIgnoreCase"><property name="Code" /><value>15854</value></condition><condition type="equal" stringComparison="OrdinalIgnoreCase"><property name="Code" /><value>99024</value></condition><condition type="equal" stringComparison="OrdinalIgnoreCase"><property name="Code" /><value>S0630</value></condition></or></definition><format><lines /></format></rule></codeeffects>
"""
xml_to_english(test_xml)    