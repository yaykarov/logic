import asyncio
from random import choice, uniform
from database import AsyncSessionLocal
from models import Provider, Game

async def create_test_data():
    async with AsyncSessionLocal() as session:
        # создаём провайдеров
        providers = [
            Provider(name="Ubisoft", email="contact@ubisoft.com"),
            Provider(name="EA", email="contact@ea.com"),
            Provider(name="Activision", email="contact@activision.com"),
            Provider(name="Bethesda", email="contact@bethesda.com"),
        ]
        session.add_all(providers)
        await session.commit()

        # новые названия игр
        game_titles = [
            "Horizon Forbidden West", "Elden Ring", "God of War Ragnarok",
            "Spider-Man: Miles Morales", "Resident Evil Village",
            "Forza Horizon 5", "Starfield", "Dying Light 2",
            "Stray", "Ratchet & Clank: Rift Apart", "Hogwarts Legacy",
            "Diablo IV", "Street Fighter 6", "Gears 6", "Final Fantasy XVI"
        ]

        # создаём 30 игр с разными провайдерами и ценами
        games = []
        for i in range(30):
            title = choice(game_titles) + f" {i+1}"  # уникальные названия
            price = round(uniform(20, 80), 2)        # цена от 20 до 80
            provider = choice(providers)
            games.append(Game(title=title, price=price, provider=provider))

        session.add_all(games)
        await session.commit()

asyncio.run(create_test_data())
print("Test data with new games created successfully!")
