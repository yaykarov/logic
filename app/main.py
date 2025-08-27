import asyncio

from handler_db import search_get_db
from cache import redis_cache
from search_schems import QueryUser
from aiokafka import AIOKafkaConsumer, errors
import asyncio
import json


KAFKA_BOOTSTRAP_SERVERS = 'kafka:9092'
REQUEST_TOPIC = 'search_topic'

import json
import asyncio
from aiokafka import AIOKafkaConsumer

from models import Game
from redis.asyncio import Redis

KAFKA_BROKERS = "kafka:9092"
RESPONSE_TOPIC = "response_topic"

async def wait_for_kafka():
    max_retries = 5
    retry_delay = 5
    for i in range(max_retries):
        try:
            consumer = AIOKafkaConsumer(
                REQUEST_TOPIC,
                bootstrap_servers=KAFKA_BROKERS,
                group_id="search_group"
            )
            await consumer.start()
            await consumer.stop()
            return True
        except Exception as e:
            print(f"Attempt {i+1} failed: {e}")
            if i < max_retries - 1:
                await asyncio.sleep(retry_delay)
    return False

async def main():
    await redis_cache.init()
    if not redis_cache:
        print('not o')
    if not await wait_for_kafka():
        print("Failed to connect to Kafka after multiple attempts")
        return
    consumer = AIOKafkaConsumer(
        REQUEST_TOPIC,
        bootstrap_servers=KAFKA_BROKERS,
        group_id="search_group"
    )
    await consumer.start()

    try:
        async for msg in consumer:
            message = json.loads(msg.value.decode("utf-8"))
            print(message)
            query = message.get("query")

            if query:
                games = [1,2,3]
                print(f"Search results: {games}")

                # Отправляем результаты в ответный топик
                
                await redis_cache.set(f"search:{query}", json.dumps(games))
    finally:
        await consumer.stop()

def search_games(query: str):
    pass

if __name__ == "__main__":
    asyncio.run(main())
