"""Client for the local API of a Solar Manager gateway (also thermondo smart)."""

from __future__ import annotations

from typing import Any

import aiohttp


class SolarManagerError(Exception):
    """The gateway could not be reached or answered with an error."""


class SolarManagerAuthError(SolarManagerError):
    """The gateway refused the API key."""


class SolarManagerLocal:
    """GET /v2/devices and /v2/point, with the optional X-API-Key header."""

    def __init__(self, session: aiohttp.ClientSession, host: str, api_key: str | None, ssl: bool) -> None:
        self._session = session
        self._base = f"{'https' if ssl else 'http'}://{host}"
        self._headers = {"X-API-Key": api_key} if api_key else {}

    async def _get(self, path: str) -> Any:
        try:
            async with self._session.get(
                f"{self._base}{path}", headers=self._headers, ssl=False,  # the gateway's certificate is self-signed
                timeout=aiohttp.ClientTimeout(total=10),
            ) as resp:
                if resp.status in (401, 403):
                    raise SolarManagerAuthError(f"{path}: HTTP {resp.status}")
                if resp.status != 200:
                    raise SolarManagerError(f"{path}: HTTP {resp.status}")
                return await resp.json(content_type=None)
        except SolarManagerError:
            raise
        except (aiohttp.ClientError, TimeoutError, ValueError) as err:
            raise SolarManagerError(f"{path}: {err}") from err

    async def devices(self) -> list[dict[str, Any]]:
        return await self._get("/v2/devices")

    async def point(self) -> dict[str, Any]:
        return await self._get("/v2/point")
