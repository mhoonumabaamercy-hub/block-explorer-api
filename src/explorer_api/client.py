"""Unified block explorer API client."""

from __future__ import annotations
from typing import Any
import httpx
from .chains import get_explorer


class ExplorerClient:
    def __init__(self, chain_id: int = 1, api_key: str = ""):
        config = get_explorer(chain_id)
        if not config:
            raise ValueError(f"Unsupported chain: {chain_id}")
        self._url = config["url"]
        self._api_key = api_key
        self._chain_id = chain_id

    async def _get(self, params: dict) -> Any:
        if self._api_key:
            params["apikey"] = self._api_key
        async with httpx.AsyncClient(timeout=15) as client:
            resp = await client.get(self._url, params=params)
            data = resp.json()
            if data.get("status") == "0" and data.get("message") != "No transactions found":
                raise ValueError(data.get("result", "Unknown error"))
            return data.get("result", [])

    async def get_balance(self, address: str) -> int:
        result = await self._get({
            "module": "account",
            "action": "balance",
            "address": address,
            "tag": "latest",
        })
        return int(result)

    async def get_transactions(
        self, address: str, page: int = 1, offset: int = 50
    ) -> list[dict]:
        return await self._get({
            "module": "account",
            "action": "txlist",
            "address": address,
            "startblock": 0,
            "endblock": 99999999,
            "page": page,
            "offset": offset,
            "sort": "desc",
        })

    async def get_token_transfers(
        self, address: str, token: str | None = None
    ) -> list[dict]:
        params = {
            "module": "account",
            "action": "tokentx",
            "address": address,
            "startblock": 0,
            "endblock": 99999999,
            "sort": "desc",
        }
        if token:
            params["contractaddress"] = token
        return await self._get(params)

    async def get_contract_abi(self, address: str) -> list[dict]:
        import json
        result = await self._get({
            "module": "contract",
            "action": "getabi",
            "address": address,
        })
        return json.loads(result) if isinstance(result, str) else result

    async def get_source_code(self, address: str) -> dict:
        result = await self._get({
            "module": "contract",
            "action": "getsourcecode",
            "address": address,
        })
        return result[0] if isinstance(result, list) else result

    async def get_internal_txs(self, address: str) -> list[dict]:
        return await self._get({
            "module": "account",
            "action": "txlistinternal",
            "address": address,
            "sort": "desc",
        })

