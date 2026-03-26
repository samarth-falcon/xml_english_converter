import os, psycopg2, logging
from dotenv import load_dotenv, find_dotenv

env_path = find_dotenv()
load_dotenv(env_path)

def connect_db():
    """
    The following function is used to prepare
    the connection from the database
    """
    # required parameters
    db_password = os.getenv("DATABASE_PASSWORD", "devacrobat")
    db_port = os.getenv("DATABASE_PORT", 5432)
    db_host = os.getenv("DATABASE_HOST", "localhost")
    
    try:
        conn = psycopg2.connect(
            dbname="postgres",
            user="postgres",
            password = db_password,
            host = db_host,
            port = db_port
        )
        return conn
    except Exception as e:
        logging.warning("Unable to connect to the database")
        return None 
    

def create_tables():
    """
    The following function is used to create
    necessary tables.
    """
    conn = connect_db()
    if conn:
        cursor = conn.cursor()
        cursor.execute(
            """
            CREATE TABLE IF NOT EXISTS xml_embeddings (
                id SERIAL PRIMARY KEY,
                rule_name TEXT,
                rule_xml TEXT,
                embeddings vector(1024)
            )    
            """
        )
        conn.commit()
        conn.close()
    else:
        logging.warning("Unable to makeup connection with database")
            
        