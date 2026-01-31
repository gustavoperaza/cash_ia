#!/usr/bin/env python3
"""
One-shot connectivity check for CASH IA  (PostgreSQL · Redis · Qdrant)
"""
import asyncio, sys, urllib.parse, httpx, redis
from pathlib import Path

ROOT = Path(__file__).parent.parent
sys.path.insert(0, str(ROOT))

from app.core.config import settings
from app.core.database import check_db_connection, get_db_version, engine
from sqlalchemy import text

# ---------- helpers ----------
def hide_pass(url: str) -> str:
    """Replace password with *** in any URL."""
    if parsed := urllib.parse.urlparse(url).password:
        return url.replace(parsed, "***")
    return url


# ---------- tests ----------
async def test_postgresql() -> bool:
    print("\n" + "=" * 60 + "\n🐘 PostgreSQL\n" + "=" * 60)
    print(f"📍 {hide_pass(str(settings.DATABASE_URL))}")

    if not await check_db_connection():
        print("❌  No connection"); return False

    version = await get_db_version()
    print(f"✅  {version.split(',')[0]}")

    async with engine.begin() as conn:
        rows = (await conn.execute(
            text("SELECT extname FROM pg_extension WHERE extname IN ('uuid-ossp','pgcrypto','vector')")
        )).fetchall()
        exts = [r[0] for r in rows]
        print(f"🔌  Extensions: {', '.join(exts) or 'none'}")
        if len(exts) < 3:
            print("⚠️   Run scripts/init_db.sql"); return False
    return True


def test_redis() -> bool:
    print("\n" + "=" * 60 + "\n🔴 Redis\n" + "=" * 60)
    print(f"📍 {hide_pass(settings.REDIS_URL)}")

    try:
        r = redis.from_url(
            settings.REDIS_URL,
            decode_responses=True,
            socket_connect_timeout=5,
            socket_timeout=5,
        )
        r.ping()
        info = r.info("server")
        print(f"✅  Redis {info['redis_version']}  mem {info.get('used_memory_human', 'N/A')}")
        r.set("__cash_ia_test__", "ok", ex=10)
        if r.get("__cash_ia_test__") == "ok":
            print("✅  read/write ok")
        return True
    except Exception as e:
        print(f"❌  {e}"); return False


async def test_qdrant() -> bool:
    print("\n" + "=" * 60 + "\n🎯 Qdrant\n" + "=" * 60)
    if not settings.QDRANT_URL:
        print("⚠️  QDRANT_URL not set (optional)"); return True
    print(f"📍 {settings.QDRANT_URL}")

    try:
        async with httpx.AsyncClient(timeout=5) as c:
            r = await c.get(f"{settings.QDRANT_URL}/")  # root endpoint
        r.raise_for_status()
        print(f"✅  {r.json().get('version', 'unknown')}")
        return True
    except Exception as e:
        print(f"❌  {e}"); return False


# ---------- main ----------
async def main() -> int:
    print("🔥" * 30 + "\n🚀  CASH IA  -  Service Check\n" + "🔥" * 30)
    pg, rd, qd = await test_postgresql(), test_redis(), await test_qdrant()
    ok = pg and rd
    print("\n" + "=" * 60 + "\n📊  SUMMARY\n" + "=" * 60)
    print(f"PostgreSQL : {'✅' if pg else '❌'}")
    print(f"Redis      : {'✅' if rd else '❌'}")
    print(f"Qdrant     : {'✅' if qd else '⚠️'}")
    print("=" * 60)
    if ok:
        print("\n🎉  All critical services UP")
    else:
        print("\n❌  Some services failed")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(asyncio.run(main()))