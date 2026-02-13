# 13-02-26[Thursday]

import time
from fastapi import Request

async def middleware_timer(request: Request, call_next):
    start_time = time.perf_counter() # start the timer
    response = await call_next(request) # response from the next middleware or route handler
    response.headers["X-Process-Time"] = f"{time.perf_counter() - start_time:.4f}s" # add the process time to the response headers
    return response # return the response with the added header