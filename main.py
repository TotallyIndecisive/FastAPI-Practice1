# 12-02-26[Thursday] - Traversy Media Crash Course
# 14-02-26[Saturday]

from fastapi import FastAPI 
from app.routes.issues import router as issues_router
from app.middleware.timer import middleware_timer
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

app.middleware("http")(middleware_timer)

#public and open
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"], # allows all domains to access this api
    allow_credentials=True, # allow credentials=True
    allow_methods=["*"], # allow methods=["GET", "POST"]
    allow_headers=["*"], # allow headers=["*"]
)

app.include_router(issues_router)
