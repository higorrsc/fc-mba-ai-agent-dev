"""Reset database module"""

from asyncio import run

from .engine import Base, close_db, engine, init_db


async def reset_db() -> None:
    """Apaga todas as tabelas do banco de dados e recria-as (idempotente)."""
    from database import models  # noqa: F401 - registra os modelos em Base.metadata

    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.drop_all)
        await conn.run_sync(Base.metadata.create_all)

    await init_db()
    await close_db()


if __name__ == "__main__":
    run(reset_db())
