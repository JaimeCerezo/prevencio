import os
import secrets

from fastapi import Depends, FastAPI, HTTPException, Response, status
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer
from sqlalchemy import select
from sqlalchemy.orm import Session
from starlette.middleware.trustedhost import TrustedHostMiddleware

from .db import get_session
from .models import Ficha
from .schemas import FichaAlta, FichaCambio, FichaSalida

app = FastAPI(title="Prevencio API", docs_url=None, redoc_url=None, openapi_url=None)

hosts = [h.strip() for h in os.environ.get("ALLOWED_HOSTS", "").split(",") if h.strip()]
app.add_middleware(TrustedHostMiddleware, allowed_hosts=hosts + ["127.0.0.1", "localhost"])

bearer = HTTPBearer(auto_error=False)


def requiere_token(cred: HTTPAuthorizationCredentials | None = Depends(bearer)) -> None:
    esperado = os.environ.get("API_TOKEN", "")
    if not esperado or cred is None or not secrets.compare_digest(
        cred.credentials.encode(), esperado.encode()
    ):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Token no válido",
            headers={"WWW-Authenticate": "Bearer"},
        )


@app.get("/healthz")
def healthz():
    return {"ok": True}


def obtener(session: Session, ficha_id: int) -> Ficha:
    ficha = session.get(Ficha, ficha_id)
    if ficha is None:
        raise HTTPException(status_code=404, detail="Ficha no encontrada")
    return ficha


auth = [Depends(requiere_token)]


@app.get("/fichas", response_model=list[FichaSalida], dependencies=auth)
def listar(session: Session = Depends(get_session)):
    return session.scalars(select(Ficha).order_by(Ficha.nombre, Ficha.id)).all()


@app.get("/fichas/{ficha_id}", response_model=FichaSalida, dependencies=auth)
def consultar(ficha_id: int, session: Session = Depends(get_session)):
    return obtener(session, ficha_id)


@app.post("/fichas", response_model=FichaSalida, status_code=201, dependencies=auth)
def alta(datos: FichaAlta, session: Session = Depends(get_session)):
    ficha = Ficha(**datos.model_dump())
    session.add(ficha)
    session.commit()
    session.refresh(ficha)
    return ficha


@app.patch("/fichas/{ficha_id}", response_model=FichaSalida, dependencies=auth)
def modificar(ficha_id: int, datos: FichaCambio, session: Session = Depends(get_session)):
    ficha = obtener(session, ficha_id)
    cambios = datos.model_dump(exclude_unset=True)
    if cambios.get("nombre", "") is None:
        raise HTTPException(status_code=422, detail="nombre no puede ser nulo")
    for campo, valor in cambios.items():
        setattr(ficha, campo, valor)
    session.commit()
    session.refresh(ficha)
    return ficha


@app.delete("/fichas/{ficha_id}", status_code=204, dependencies=auth)
def baja(ficha_id: int, session: Session = Depends(get_session)):
    ficha = obtener(session, ficha_id)
    session.delete(ficha)
    session.commit()
    return Response(status_code=204)
