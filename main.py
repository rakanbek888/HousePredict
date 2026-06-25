import uvicorn
from fastapi import FastAPI
from House_app.api import predict

House_app = FastAPI()
House_app.include_router(predict.predict_router)




if __name__ == '__main__':
    uvicorn.run(House_app, host='127.0.0.1', port=8000)