import os
import json
import requests

from requests.auth import HTTPBasicAuth


# =====================================
# ETPC BITCOIN ADDRESS CONFIGURATION
# =====================================

ETPC_CONFIG = {
    "project": "ETPC",
    "network": "mainnet",
    "asset": "BTC",
    "symbol": "BTC",
    "address_type": "bech32",
    "address_prefix": "bc1",
    "derivation_path": "m/84'/0'/0'/0/index",
    "unit": "BTC",
    "fee_unit": "sat/vB"
}


# =====================================
# BITCOIN CORE RPC
# =====================================

RPC_URL = os.getenv(
    "BTC_RPC_URL",
    "http://127.0.0.1:8332/"
)

RPC_USER = os.getenv("BTC_RPC_USER")
RPC_PASSWORD = os.getenv("BTC_RPC_PASSWORD")


def bitcoin_rpc(method, params=None):

    if not RPC_USER or not RPC_PASSWORD:
        raise RuntimeError("Bitcoin RPC credentials not configured")

    payload = {
        "jsonrpc": "2.0",
        "id": "ETPC",
        "method": method,
        "params": params or []
    }

    response = requests.post(
        RPC_URL,
        json=payload,
        auth=HTTPBasicAuth(RPC_USER, RPC_PASSWORD),
        timeout=30
    )

    response.raise_for_status()

    result = response.json()

    if result.get("error"):
        raise RuntimeError(result["error"])

    return result["result"]


# =====================================
# CREATE ETPC BITCOIN ADDRESS
# =====================================

def create_etpc_address():

    address = bitcoin_rpc(
        "getnewaddress",
        ["ETPC-RECEIVING", "bech32"]
    )

    if not address.startswith("bc1q"):
        raise RuntimeError("Unexpected Bitcoin Mainnet address type")

    validation = bitcoin_rpc(
        "validateaddress",
        [address]
    )

    if not validation.get("isvalid"):
        raise RuntimeError("Invalid Bitcoin address")

    record = {
        "project": "ETPC",
        "network": "Bitcoin Mainnet",
        "asset": "BTC",
        "address_type": "Native SegWit",
        "address": address,
        "is_valid": True
    }

    with open("etpc_address.json", "w") as file:
        json.dump(record, file, indent=4)

    return record


# =====================================
# VALIDATE ADDRESS
# =====================================

def validate_etpc_address(address):

    result = bitcoin_rpc(
        "validateaddress",
        [address]
    )

    return {
        "address": address,
        "valid": result.get("isvalid", False),
        "network": ETPC_CONFIG["network"],
        "script_type": result.get("scriptPubKey")
    }


# =====================================
# ETPC TRANSACTION PARAMETERS
# =====================================

def transaction_parameters(
    recipient,
    amount,
    fee_rate
):

    amount = float(amount)
    fee_rate = float(fee_rate)

    if amount <= 0:
        raise ValueError("Invalid BTC amount")

    if fee_rate <= 0:
        raise ValueError("Invalid fee rate")

    validation = bitcoin_rpc(
        "validateaddress",
        [recipient]
    )

    if not validation.get("isvalid"):
        raise ValueError("Invalid recipient address")

    if validation.get("iswitness") is not True:
        raise ValueError("Recipient must use SegWit")

    return {
        "project": "ETPC",
        "network": "Bitcoin Mainnet",
        "asset": "BTC",
        "recipient": recipient,
        "amount_btc": amount,
        "fee_rate_sat_vb": fee_rate,
        "broadcast": False
    }


# =====================================
# MAIN
# =====================================

if __name__ == "__main__":

    print("ETPC BITCOIN ADDRESS SYSTEM")

    address_data = create_etpc_address()

    print(json.dumps(
        address_data,
        indent=4
    ))
