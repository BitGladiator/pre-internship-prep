import asyncio
import aiohttp


async def fetch_user(session, user_id):
    url = f"https://jsonplaceholder.typicode.com/users/{user_id}"

    try:
        async with session.get(url) as response:
            response.raise_for_status()
            user = await response.json()

            print("User:", user["name"])
            print("Email:", user["email"])
            print()

            return user

    except (aiohttp.ClientError, asyncio.TimeoutError) as error:
        print(f"Failed to fetch user {user_id}: {error}")
        return None


async def main():
    timeout = aiohttp.ClientTimeout(total=10)

    async with aiohttp.ClientSession(timeout=timeout) as session:
        tasks = [
            fetch_user(session, user_id)
            for user_id in range(1, 6)
        ]

        results = await asyncio.gather(*tasks)

        successful_users = [
            user for user in results if user is not None
        ]

        print("Total successful users:", len(successful_users))


if __name__ == "__main__":
    asyncio.run(main())
