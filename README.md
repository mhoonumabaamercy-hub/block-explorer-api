# block-explorer-api

Unified client for Etherscan, Polygonscan, Arbiscan, and other compatible block explorers.

## Usage

```python
import asyncio
from explorer_api import ExplorerClient

client = ExplorerClient(chain_id=1, api_key="YOUR_KEY")

async def main():
    balance = await client.get_balance("0xd8da6bf26964af9d7eed9e03e53415d37aa96045")
    print(f"Balance: {balance / 1e18:.4f} ETH")
    
    txs = await client.get_transactions("0xd8da6bf26964af9d7eed9e03e53415d37aa96045")
    print(f"Recent txs: {len(txs)}")

asyncio.run(main())
```

## Supported Chains

Ethereum, Polygon, Arbitrum, Optimism, Base, BSC, Avalanche.

## License

MIT
