from sqlalchemy import select
from sqlalchemy.orm import joinedload
from app.models import Game, Provider
from app.database import AsyncSessionLocal


async def search_games(
    title: str = None,
    min_price: float = None,
    max_price: float = None,
    provider_name: str = None,
    is_published: bool = None,
):
    """
    Асинхронный поиск игр с фильтрами.
    """
    async with AsyncSessionLocal() as session:
        stmt = select(Game).options(joinedload(Game.provider))

        if title:
            stmt = stmt.where(Game.title.ilike(f"%{title}%"))
        if min_price is not None:
            stmt = stmt.where(Game.price >= min_price)
        if max_price is not None:
            stmt = stmt.where(Game.price <= max_price)
        if is_published is not None:
            stmt = stmt.where(Game.is_published == is_published)

        result = await session.execute(stmt)
        games = result.scalars().all()

        if provider_name:
            games = [g for g in games if g.provider and g.provider.name.lower() == provider_name.lower()]

        return [
            {
                "title": game.title,
                "price": float(game.price),
                "provider": game.provider.name if game.provider else None,
                "is_published": game.is_published,
            }
            for game in games
        ]
