from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware 
from app.api import applications, lenders, underwriting, results

app = FastAPI(title="Lender Matching Platform")


app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],  # frontend URL
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ---------------------------------------------

app.include_router(applications.router, prefix="/applications" ,  tags=["Applications"])
app.include_router(lenders.router, prefix="/lenders")
app.include_router(underwriting.router, prefix="/underwriting")
app.include_router(results.router, prefix="/results")
