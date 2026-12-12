from app.api import app
import uvicorn

if __name__ == "__main__":
    #ASGI WebServer
    uvicorn.run(
        "app.api:app", #Inside 'app' folder there is 'api' file and in that 'app' is there.
        host="0.0.0.0", 
        port=8080,
        reload=True #Everytime any change happens it should autometically reload after saving.
    )
