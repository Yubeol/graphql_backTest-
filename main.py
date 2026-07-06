import strawberry
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from strawberry.fastapi import GraphQLRouter

from database import SessionLocal, engine, Base
from models.employees.model import Employees
from graphql_api.employees.query import Query
from graphql_api.employees.mutation import Mutation


def get_context():
    db = SessionLocal()
    try:
        yield {"db": db}
    finally:
        db.close()


Base.metadata.create_all(bind=engine)

schema = strawberry.Schema(
    query=Query,
    mutation=Mutation,
)
graphql_app = GraphQLRouter(schema, context_getter=get_context)

app = FastAPI()

@app.on_event("startup")
def on_startup():
    Base.metadata.create_all(bind=engine)

origins = [
    "http://localhost",
    "http://localhost:5173",
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


app.include_router(graphql_app, prefix="/graphql")


@app.get("/")
def read_root():
    return {"message": "Loading..."}