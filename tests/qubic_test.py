import requests

RPC_URL = "https://testnet-rpc.qubic.org"  # or mainnet if you want

def get_status():
    url = f"{RPC_URL}/v1/status"
    resp = requests.get(url)
    resp.raise_for_status()
    return resp.json()

if __name__ == "__main__":
    status = get_status()
    print("Network status:", status)
    # Example: print current tick if available
    print("Last processed tick number:", status.get("lastProcessedTick", {}).get("tickNumber"))