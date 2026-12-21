import sys
import uvicorn
from pathlib import Path

from fastapi import FastAPI


sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from src.database import Base, engine
from src.models.clients import ClientsORM
from src.models.memberships import MembershipsORM
from src.models.tariffs import TarrifsORM
from src.models.visits import VisitsORM
from src.seeds.tariffs import seed_tariffs


from src.api.tariffs import router as tarrifs_router
from src.api.clients import router as clients_router

app = FastAPI()

app.include_router(tarrifs_router)
app.include_router(clients_router)

def main():
    Base.metadata.create_all(engine)
    seed_tariffs()

if __name__ == '__main__':
    main()
    uvicorn.run("src.main:app", host="0.0.0.0", reload=True)
