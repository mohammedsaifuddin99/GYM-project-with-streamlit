
from fastapi import FastAPI
from src.members import router as memb_router
from src.attendance import router as atten_router
from src.payments import router as pay_router 
 
app = FastAPI()
 
app.include_router(memb_router)
app.include_router(atten_router)
app.include_router(pay_router)