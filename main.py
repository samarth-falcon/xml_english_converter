import uvicorn
from fastapi import FastAPI
from api import medical_xml

app = FastAPI()
app.include_router(medical_xml.xml_router)

app.get("/")
def root():
    return {"Message": "Welcome to md_Audit xml generator application"}


if __name__ == "__main__":
    uvicorn.run(
        "main:app",
        host = "0.0.0.0",
        port = 5005,
        reload = True
    )