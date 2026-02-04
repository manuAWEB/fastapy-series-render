from sqlmodel import SQLModel, Field

class Serie(SQLModel, table=True):
    id: int | None = Field(default=None, primary_key=True)
    titulo: str
