import asyncio
from search_games import search_games


async def main():
    # Пример поиска всех игр
    result_all = await search_games()
    print("Все игры:", result_all)

    # Пример поиска по названию
    result_fifa = await search_games(title="FIFA")
    print("Игры с 'FIFA' в названии:", result_fifa)

    # Пример поиска по цене
    result_price = await search_games(min_price=10, max_price=50)
    print("Игры с ценой 10-50:", result_price)

    # Пример поиска по провайдеру
    result_provider = await search_games(provider_name="EA Sports")
    print("Игры от EA Sports:", result_provider)

    # Пример поиска только опубликованных
    result_published = await search_games(is_published=True)
    print("Опубликованные игры:", result_published)

asyncio.run(main())
