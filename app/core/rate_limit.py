from collections import defaultdict,deque
from time import time
from fastapi import Request,HTTPException
from app.config import settings

_hits=defaultdict(deque)
async def rate_limit(request:Request):
    key=request.client.host if request.client else "unknown"
    now=time(); q=_hits[key]
    while q and now-q[0]>settings.RATE_LIMIT_WINDOW_SECONDS:q.popleft()
    if len(q)>=settings.RATE_LIMIT_REQUESTS: raise HTTPException(429,"Rate limit exceeded")
    q.append(now)
