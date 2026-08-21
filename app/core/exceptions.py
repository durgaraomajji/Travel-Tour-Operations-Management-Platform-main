from fastapi import Request
from fastapi.responses import JSONResponse
from sqlalchemy.exc import IntegrityError

def integrity_handler(request:Request,exc:IntegrityError):
    return JSONResponse(status_code=409,content={"detail":"Database integrity constraint violated"})
