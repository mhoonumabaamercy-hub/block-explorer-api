"""Chain-specific explorer configurations."""

from __future__ import annotations

EXPLORERS = {
    1: {"name": "Etherscan", "url": "https://api.etherscan.io/api", "type": "etherscan"},
    137: {"name": "Polygonscan", "url": "https://api.polygonscan.com/api", "type": "etherscan"},
    42161: {"name": "Arbiscan", "url": "https://api.arbiscan.io/api", "type": "etherscan"},
    10: {"name": "Optimistic Etherscan", "url": "https://api-optimistic.etherscan.io/api", "type": "etherscan"},
    8453: {"name": "Basescan", "url": "https://api.basescan.org/api", "type": "etherscan"},
    56: {"name": "BscScan", "url": "https://api.bscscan.com/api", "type": "etherscan"},
    43114: {"name": "Snowtrace", "url": "https://api.snowtrace.io/api", "type": "etherscan"},
}


def get_explorer(chain_id: int) -> dict | None:
    return EXPLORERS.get(chain_id)


def supported_chains() -> list[int]:
    return list(EXPLORERS.keys())

