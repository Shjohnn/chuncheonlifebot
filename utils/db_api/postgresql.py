from typing import Union
import os
import asyncpg
from asyncpg import Connection
from asyncpg.pool import Pool
from typing import Union
from data import config
from dotenv import load_dotenv
load_dotenv()
# class Database:
#     def __init__(self):
#         self.pool: Union[Pool, None] = None
#
#     async def create(self):
#         self.pool = await asyncpg.create_pool(
#             user=config.DB_USER,
#             password=config.DB_PASS,
#             host=config.DB_HOST,
#             database=config.DB_NAME,
#         )

class Database:
    def __init__(self):
        self.pool: Union[Pool, None] = None

    async def create(self):
        self.pool = await asyncpg.create_pool(
            user=os.getenv("DB_USER"),
            password=os.getenv("DB_PASS"),
            host=os.getenv("DB_HOST"),
            port=os.getenv("DB_PORT"),          # qo‘shdik
            database=os.getenv("DB_NAME"),
        )
    async def execute(
            self,
            command,
            *args,
            fetch: bool = False,
            fetchval: bool = False,
            fetchrow: bool = False,
            execute: bool = False,
    ):
        async with self.pool.acquire() as connection:
            connection: Connection
            async with connection.transaction():
                if fetch:
                    result = await connection.fetch(command, *args)
                elif fetchval:
                    result = await connection.fetchval(command, *args)
                elif fetchrow:
                    result = await connection.fetchrow(command, *args)
                elif execute:
                    result = await connection.execute(command, *args)
            return result

    # ================= main_users TABLE =================
    async def create_table_main_users(self):
        sql = """
        CREATE TABLE IF NOT EXISTS main_users (
            id SERIAL PRIMARY KEY,
            full_name VARCHAR(255) NOT NULL,
            username VARCHAR(255) NULL,
            telegram_id BIGINT NOT NULL UNIQUE,
            is_donater BOOLEAN DEFAULT FALSE   
        );
        """
        await self.execute(sql, execute=True)

    @staticmethod
    def format_args(sql, parameters: dict):
        sql += " AND ".join(
            [f"{item} = ${num}" for num, item in enumerate(parameters.keys(), start=1)]
        )
        return sql, tuple(parameters.values())

    async def add_user(self, full_name, username, telegram_id, is_donater=False):
        sql = """
        INSERT INTO main_users (full_name, username, telegram_id, is_donater)
        VALUES($1, $2, $3, $4) returning *
        """
        return await self.execute(sql, full_name, username, telegram_id, is_donater, fetchrow=True)

    async def select_all_main_users(self):
        sql = "SELECT * FROM main_users"
        return await self.execute(sql, fetch=True)

    async def select_user(self, **kwargs):
        sql = "SELECT * FROM main_users WHERE "
        sql, parameters = self.format_args(sql, parameters=kwargs)
        return await self.execute(sql, *parameters, fetchrow=True)

    async def select_donaters(self):
        sql = "SELECT * FROM main_users WHERE is_donater = TRUE"
        return await self.execute(sql, fetch=True)

    async def select_donater_ids(self):
        sql = "SELECT telegram_id FROM main_users WHERE is_donater = TRUE"
        rows = await self.execute(sql, fetch=True)
        return [row["telegram_id"] for row in rows]

    async def set_donater(self, telegram_id, is_donater=True):
        sql = "UPDATE main_users SET is_donater=$1 WHERE telegram_id=$2"
        return await self.execute(sql, is_donater, telegram_id, execute=True)

    async def count_main_users(self):
        sql = "SELECT COUNT(*) FROM main_users"
        return await self.execute(sql, fetchval=True)

    async def update_user_is_donater(self, telegram_id: int, is_donater: bool):
        sql = "UPDATE main_users SET is_donater=$1 WHERE telegram_id=$2"
        return await self.execute(sql, is_donater, telegram_id, execute=True)

    async def update_user_username(self, username, telegram_id):
        sql = "UPDATE main_users SET username=$1 WHERE telegram_id=$2"
        return await self.execute(sql, username, telegram_id, execute=True)

    async def delete_main_users(self):
        await self.execute("DELETE FROM main_users WHERE TRUE", execute=True)

    async def drop_main_users(self):
        await self.execute("DROP TABLE main_users", execute=True)

    async def select_all_user_ids(self):
        sql = "SELECT telegram_id FROM main_users"
        rows = await self.execute(sql, fetch=True)
        return [row['telegram_id'] for row in rows]

    # ===================== DONATES TABLE =====================
    async def create_donates(self):
        sql = """
        CREATE TABLE IF NOT EXISTS donates (
            id SERIAL PRIMARY KEY,
            user_id INT REFERENCES main_users(id) ON DELETE CASCADE,
            amount INT DEFAULT 0,
            date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            image_url VARCHAR(255) NULL
        );
        """
        await self.execute(sql, execute=True)

    async def add_donate(self, user_id: int, amount: int, image_url: str = None):
        sql = """
        INSERT INTO donates (user_id, amount, image_url, date)
        VALUES ($1, $2, $3, NOW())
        RETURNING *
        """
        return await self.execute(sql, user_id, amount, image_url, fetchrow=True)

    async def select_all_donates(self):
        sql = "SELECT * FROM donates"
        return await self.execute(sql, fetch=True)

    async def select_donate(self, **kwargs):
        sql = "SELECT * FROM donates WHERE "
        sql, parameters = self.format_args(sql, parameters=kwargs)
        return await self.execute(sql, *parameters, fetchrow=True)

    async def select_user_donates(self, user_id: int):
        sql = "SELECT * FROM donates WHERE user_id=$1 ORDER BY date DESC"
        return await self.execute(sql, user_id, fetch=True)

    async def count_all_donates(self):
        sql = "SELECT COUNT(*) FROM donates"
        return await self.execute(sql, fetchval=True)

    async def sum_all_donates(self):
        sql = "SELECT COALESCE(SUM(amount), 0) FROM donates"
        return await self.execute(sql, fetchval=True)

    async def update_donate_amount(self, donate_id: int, amount: int):
        sql = "UPDATE donates SET amount=$1 WHERE id=$2"
        return await self.execute(sql, amount, donate_id, execute=True)

    async def delete_donate(self, donate_id: int):
        sql = "DELETE FROM donates WHERE id=$1"
        return await self.execute(sql, donate_id, execute=True)

    async def drop_donates(self):
        await self.execute("DROP TABLE donates", execute=True)

# ===================== LOCATIONS TABLE =====================
    async def create_locations(self):
        sql = """
        CREATE TABLE IF NOT EXISTS locations (
            id SERIAL PRIMARY KEY,
            nomi VARCHAR(100) NOT NULL,
            url VARCHAR(500) NOT NULL,
            location_image VARCHAR(500) NULL
        );
        """
        await self.execute(sql, execute=True)

    async def add_location(self, nomi: str, url: str, location_image: str = None):
        sql = """
        INSERT INTO locations (nomi, url, location_image)
        VALUES ($1, $2, $3)
        RETURNING *
        """
        return await self.execute(sql, nomi, url, location_image, fetchrow=True)

    async def select_all_locations(self):
        query = "SELECT id, nomi, url, location_image FROM locations"
        rows = await self.pool.fetch(query)
        return [dict(row) for row in rows]

    async def select_location(self, **kwargs):
        sql = "SELECT * FROM locations WHERE "
        sql, parameters = self.format_args(sql, parameters=kwargs)
        return await self.execute(sql, *parameters, fetchrow=True)

    async def select_location_by_nomi(self, nomi: str):
        sql = "SELECT * FROM locations WHERE nomi=$1"
        return await self.execute(sql, nomi, fetchrow=True)

    async def count_all_locations(self):
        sql = "SELECT COUNT(*) FROM locations"
        return await self.execute(sql, fetchval=True)

    async def select_location_by_id(self, location_id):
        sql = "SELECT id, nomi, url, location_image FROM locations WHERE id = $1"
        return await self.pool.fetchrow(sql, location_id)

    async def update_location(self, location_id: int, nomi: str = None, url: str = None, location_image: str = None):
        updates = []
        parameters = []
        if nomi is not None:
            updates.append("nomi=$1")
            parameters.append(nomi)
        if url is not None:
            updates.append(f"url=${len(parameters) + 1}")
            parameters.append(url)
        if location_image is not None:
            updates.append(f"location_image=${len(parameters) + 1}")
            parameters.append(location_image)

        if not updates:
            return None

        parameters.append(location_id)
        sql = f"UPDATE locations SET {', '.join(updates)} WHERE id=${len(parameters)}"
        return await self.execute(sql, *parameters, execute=True)

    async def delete_location(self, location_id: int):
        sql = "DELETE FROM locations WHERE id=$1"
        return await self.execute(sql, location_id, execute=True)

    async def drop_locations(self):
        await self.execute("DROP TABLE locations", execute=True)