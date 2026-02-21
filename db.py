from __future__ import annotations

import os
from dataclasses import dataclass

import psycopg  # пакет "psycopg" (psycopg3)


@dataclass(frozen=True)
class PgConfig:
    host: str
    port: int
    dbname: str
    user: str
    password: str


def load_pg_config() -> PgConfig:
    """
    Загружает параметры подключения к PostgreSQL из переменных окружения.

    Требуются:
      PG_HOST, PG_PORT, PG_DBNAME, PG_USER, PG_PASSWORD
    """
    host = os.getenv("PG_HOST")
    port_s = os.getenv("PG_PORT")
    dbname = os.getenv("PG_DBNAME")
    user = os.getenv("PG_USER")
    password = os.getenv("PG_PASSWORD")

    missing = [k for k, v in {
        "PG_HOST": host,
        "PG_PORT": port_s,
        "PG_DBNAME": dbname,
        "PG_USER": user,
        "PG_PASSWORD": password,
    }.items() if not v]

    if missing:
        raise RuntimeError(
            "Не заданы переменные окружения для подключения к БД: "
            + ", ".join(missing)
        )

    return PgConfig(
        host=host,
        port=int(port_s),
        dbname=dbname,
        user=user,
        password=password,
    )


def connect_pg(cfg: PgConfig) -> psycopg.Connection:
    """
    Создаёт соединение с PostgreSQL (psycopg3).
    """
    return psycopg.connect(
        host=cfg.host,
        port=cfg.port,
        dbname=cfg.dbname,
        user=cfg.user,
        password=cfg.password,
    )