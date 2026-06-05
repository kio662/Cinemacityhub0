import asyncio
import aiohttp
from config import RENDER_URL


async def self_ping():
    """Ping own /health URL every 10 minutes to prevent Render from sleeping."""
    if not RENDER_URL:
        print("[PINGER] RENDER_URL not set — self-ping disabled.")
        return

    await asyncio.sleep(60)          # Wait 1 min before first ping

    while True:
        try:
            async with aiohttp.ClientSession() as session:
                async with session.get(
                    f"{RENDER_URL}/health", timeout=aiohttp.ClientTimeout(total=10)
                ) as resp:
                    print(f"[PINGER] Self-ping → {resp.status}")
        except Exception as e:
            print(f"[PINGER] Ping failed: {e}")

        await asyncio.sleep(600)     # Ping every 10 minutes
