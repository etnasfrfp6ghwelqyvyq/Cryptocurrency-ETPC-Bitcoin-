## Python, API, RPC, Mempool, Bitcoin Explorer, Asset Reserv

    ข้อมูลหลักของโครงการ
 ),  
   Parameter	Value
Project Name	ETPC-Bitcoin-Mempool
Project ID	PR22NOV22
Version	1.0.0
Release	Initial Repository
Blockchain	Bitcoin
Network	Bitcoin Mainnet
Asset	Bitcoin
Symbol	BTC
Maximum Supply	21,000,000 BTC
Smallest Unit	Satoshi
Satoshi per BTC	100,000,000
Reference Currency	USD
Primary Explorer	Bitcoin.com Explorer
Secondary Explorer	Mempool.space
API Framework	FastAPI
Programming Language	Python 3.12+
Data Format	JSON
Database	SQLite / PostgreSQL
Transaction Format	Raw Transaction / PSBT
Address Standard	Legacy / SegWit / Taproot
Consensus	Proof of Work
Data Mode	Read-only
Reserve Record	PR22NOV22
โครงสร้างข้อมูล Binance ที่นำเข้าระบบ
Parameter	Recorded Value
Organization	Binance
Record ID	PR22NOV22
Asset	BTC
Asset Name	Bitcoin
Reported Balance	582,485.92939085 BTC
Number of Addresses	Not provided
Source	User-provided Binance snapshot
Snapshot Date	22 November 2022 (ตามรหัส PR22NOV22)
Verification Status	Pending
On-chain Verification	Not performed
USD Valuation	Not calculated
Data Classification	External Reference Record
ข้อสำคัญ: ตัวเลข 582,485.92939085 BTC เป็นยอดที่ได้รับจากข้อมูลที่คุณส่งมา ไม่ใช่ยอดที่ตรวจสอบแล้วว่าเป็นยอดสินทรัพย์ปัจจุบันของ Binance และไม่ควรนำไปกล่าวอ้างว่าเป็นยอดสำรองที่พิสูจน์แล้ว),
 
 ),
   สถาปัตยกรรมระบบ
กำหนดระบบออกเป็น 6 ส่วน
1. ETPC Core: จัดการพารามิเตอร์และกฎของโครงการ
2. Bitcoin.com Explorer: ดึงข้อมูล Blockchain และตรวจสอบ Address, Transaction และ Block
3. Mempool API: ตรวจสอบ UTXO, Fees, Mempool และ Transaction Status
4. Reserve Registry: จัดเก็บข้อมูลสำรองสินทรัพย์
5. Verification Engine: ตรวจสอบความถูกต้องและสถานะของข้อมูล
6. Audit Log: เก็บประวัติการนำเข้า แก้ไข และตรวจสอบข้อมูล
การเชื่อมต่อ Bitcoin.com Explorer ใช้ API แบบอ่านข้อมูล และ Mempool.space ใช้เป็นแหล่งข้อมูลประกอบ ไม่ใช่ระบบที่มีอำนาจควบคุม Bitcoin Blockchain

),
  README.md — ฉบับเต็มสำหรับ Repository

# ETPC-Bitcoin-Mempool

### Bitcoin Mainnet Asset Reserve & Blockchain Verification System

[![Bitcoin](https://img.shields.io/badge/Blockchain-Bitcoin-orange)](https://www.bitcoin.com/explorer/btc/)
[![Network](https://img.shields.io/badge/Network-Mainnet-blue)]
[![Python](https://img.shields.io/badge/Python-3.12%2B-yellow)]
[![API](https://img.shields.io/badge/API-FastAPI-green)]
[![Version](https://img.shields.io/badge/Version-1.0.0-blue)]
[![Status](https://img.shields.io/badge/Status-Development-orange)]

---

## 1. Project Information

| Parameter | Value |
|---|---|
| Project Name | ETPC-Bitcoin-Mempool |
| Project ID | PR22NOV22 |
| Version | 1.0.0 |
| Project Type | Bitcoin Asset Reserve Registry |
| Blockchain | Bitcoin |
| Network | Bitcoin Mainnet |
| Asset Name | Bitcoin |
| Symbol | BTC |
| Maximum Supply | 21,000,000 BTC |
| Unit | BTC / Satoshi |
| Reference Currency | USD |
| Primary Explorer | Bitcoin.com |
| Secondary Explorer | Mempool.space |
| Programming Language | Python |
| Runtime | Python 3.12+ |
| API Framework | FastAPI |
| Database | SQLite / PostgreSQL |
| Data Format | JSON |
| Transaction Format | PSBT / Raw Transaction |
| Consensus | Proof of Work |
| Address Encoding | Base58Check / Bech32 / Bech32m |
| Data Classification | Asset Reserve Records |
| Access Mode | Read-only |
| License | MIT (proposed) |

## 2. Project Objectives

ETPC-Bitcoin-Mempool is a Python-based Bitcoin data management and reserve verification project.

The system is designed to:

- Record Bitcoin asset reserve information.
- Monitor Bitcoin blockchain data.
- Retrieve wallet address information.
- Check transaction confirmations.
- Retrieve UTXO information.
- Monitor mempool transactions.
- Retrieve Bitcoin network fees.
- Calculate BTC and Satoshi balances.
- Maintain historical reserve records.
- Generate verification and audit reports.
- Compare reported reserves with independently verified on-chain data.

The project uses Bitcoin.com Explorer as its primary blockchain data reference and Mempool.space as a supplementary data provider.

## 3. Bitcoin Network Configuration

```yaml
bitcoin:
  blockchain: Bitcoin
  network: mainnet
  symbol: BTC

  monetary:
    maximum_supply: 21000000
    decimals: 8
    satoshi_per_btc: 100000000
    maximum_supply_satoshi: 2100000000000000

  consensus:
    algorithm: Proof of Work
    block_time_target_seconds: 600
    halving_interval_blocks: 210000

  address:
    legacy_prefix: "1"
    p2sh_prefix: "3"
    segwit_prefix: "bc1q"
    taproot_prefix: "bc1p"

  transaction:
    format: PSBT
    serialization: Bitcoin Transaction
    fee_unit: sat/vB

  security:
    private_key_storage: disabled
    signing: external_wallet
    transaction_broadcast: disabled
```

## 4. API Provider Configuration

### Primary Provider: Bitcoin.com

```python
BITCOIN_COM_API = {
    "name": "Bitcoin.com Explorer",
    "base_url": "https://www.bitcoin.com",
    "network": "bitcoin-mainnet",

    "endpoints": {
        "address": "/explorer/btc/address/{address}/",
        "transaction": "/explorer/btc/tx/{txid}/",
        "block": "/explorer/btc/block/{block_id}/",
    },

    "response_format": "json",
    "query_parameter": "?format=json",
    "authentication": None,
    "access_mode": "read-only"
}
```

### Secondary Provider: Mempool.space

```python
MEMPOOL_API = {
    "name": "Mempool.space",
    "base_url": "https://mempool.space/api",

    "endpoints": {
        "address": "/address/{address}",
        "utxo": "/address/{address}/utxo",
        "transaction": "/tx/{txid}",
        "block": "/block/{hash}",
        "block_height": "/blocks/tip/height",
        "mempool": "/mempool",
        "fees": "/v1/fees/recommended",
        "price": "/v1/prices"
    },

    "authentication": None,
    "access_mode": "read-only"
}
```

## 5. Asset Reserve Registry

### Binance Reference Record

```json
{
  "project_id": "PR22NOV22",
  "project_name": "ETPC-Bitcoin-Mempool",
  "record_type": "EXTERNAL_ASSET_RESERVE",

  "organization": {
    "name": "Binance",
    "category": "Cryptocurrency Exchange",
    "source_type": "User Provided Snapshot"
  },

  "asset": {
    "name": "Bitcoin",
    "symbol": "BTC",
    "network": "Bitcoin Mainnet",
    "decimals": 8
  },

  "reserve": {
    "reported_balance": "582485.92939085",
    "unit": "BTC",
    "number_of_addresses": null,
    "snapshot_reference": "PR22NOV22"
  },

  "verification": {
    "status": "PENDING",
    "onchain_verified": false,
    "proof_of_reserves_verified": false,
    "merkle_proof_available": false,
    "address_ownership_verified": false
  },

  "metadata": {
    "currency_reference": "USD",
    "snapshot_date": "2022-11-22",
    "record_status": "REFERENCE_ONLY"
  }
}
```

### Reserve Calculation Parameters

| Parameter | Value |
|---|---|
| Reported Reserve | 582,485.92939085 BTC |
| Maximum Supply | 21,000,000 BTC |
| Reserve Percentage | Calculated against maximum supply |
| Verification | Pending |
| Confirmation | Not established |
| Ownership | Not established |

## 6. Python Core Configuration

Install dependencies:

```bash
pip install fastapi uvicorn httpx pydantic pydantic-settings
```

Create `config.py`:

```python
from pydantic_settings import BaseSettings


class Settings(BaseSettings):

    PROJECT_NAME: str = "ETPC-Bitcoin-Mempool"
    PROJECT_ID: str = "PR22NOV22"
    VERSION: str = "1.0.0"

    BITCOIN_NETWORK: str = "mainnet"

    MAX_SUPPLY_BTC: int = 21_000_000
    SATOSHI_PER_BTC: int = 100_000_000

    BITCOIN_COM_URL: str = (
        "https://www.bitcoin.com"
    )

    MEMPOOL_API_URL: str = (
        "https://mempool.space/api"
    )

    DATABASE_URL: str = (
        "sqlite:///./etpc_bitcoin.db"
    )

    REQUEST_TIMEOUT: int = 20

    class Config:
        env_file = ".env"


settings = Settings()
```

## 7. Bitcoin API Provider

Create `providers.py`:

```python
import httpx

from config import settings


class BitcoinProvider:

    def __init__(self):
        self.timeout = settings.REQUEST_TIMEOUT

    async def get_bitcoincom(self, endpoint):

        url = (
            settings.BITCOIN_COM_URL
            + endpoint
        )

        async with httpx.AsyncClient(
            timeout=self.timeout
        ) as client:

            response = await client.get(
                url,
                headers={
                    "Accept": "application/json"
                }
            )

            response.raise_for_status()

            return response.json()

    async def get_mempool(self, endpoint):

        url = (
            settings.MEMPOOL_API_URL
            + endpoint
        )

        async with httpx.AsyncClient(
            timeout=self.timeout
        ) as client:

            response = await client.get(url)

            response.raise_for_status()

            return response.json()

    async def get_address(self, address):

        return await self.get_mempool(
            f"/address/{address}"
        )

    async def get_utxo(self, address):

        return await self.get_mempool(
            f"/address/{address}/utxo"
        )

    async def get_transaction(self, txid):

        return await self.get_mempool(
            f"/tx/{txid}"
        )

    async def get_fees(self):

        return await self.get_mempool(
            "/v1/fees/recommended"
        )

    async def get_chain_height(self):

        return await self.get_mempool(
            "/blocks/tip/height"
        )
```

## 8. Asset Reserve Calculation Engine

Create `reserve.py`:

```python
from decimal import Decimal


MAX_SUPPLY = Decimal("21000000")

SATOSHI_PER_BTC = Decimal("100000000")


def btc_to_satoshi(btc):

    value = Decimal(str(btc))

    if value < 0:
        raise ValueError("Negative BTC is invalid")

    satoshi = value * SATOSHI_PER_BTC

    if satoshi != satoshi.to_integral_value():
        raise ValueError("Maximum precision is 8 decimals")

    return int(satoshi)


def satoshi_to_btc(satoshi):

    return (
        Decimal(str(satoshi))
        / SATOSHI_PER_BTC
    )


def calculate_reserve_percentage(balance):

    balance = Decimal(str(balance))

    return (
        balance / MAX_SUPPLY
    ) * Decimal("100")


def validate_supply(balance):

    balance = Decimal(str(balance))

    return (
        Decimal("0") <= balance <= MAX_SUPPLY
    )


def reserve_report(balance):

    balance = Decimal(str(balance))

    return {
        "asset": "BTC",
        "reported_balance": str(balance),
        "satoshi": btc_to_satoshi(balance),
        "maximum_supply": str(MAX_SUPPLY),
        "reserve_percentage": str(
            calculate_reserve_percentage(balance)
        ),
        "supply_valid": validate_supply(balance)
    }
```

## 9. FastAPI Application

Create `main.py`:

```python
from fastapi import FastAPI, HTTPException

from providers import BitcoinProvider
from reserve import reserve_report

app = FastAPI(
    title="ETPC-Bitcoin-Mempool",
    version="1.0.0",
    description=(
        "Bitcoin Mainnet Asset Reserve "
        "and Blockchain Verification API"
    )
)

provider = BitcoinProvider()


@app.get("/")
async def root():

    return {
        "project": "ETPC-Bitcoin-Mempool",
        "project_id": "PR22NOV22",
        "version": "1.0.0",
        "network": "Bitcoin Mainnet",
        "asset": "BTC",
        "maximum_supply": 21000000,
        "status": "operational"
    }


@app.get("/api/v1/bitcoin/address/{address}")
async def get_address(address: str):

    try:
        return await provider.get_address(address)

    except Exception as error:

        raise HTTPException(
            status_code=502,
            detail=str(error)
        )


@app.get("/api/v1/bitcoin/utxo/{address}")
async def get_utxo(address: str):

    try:
        return await provider.get_utxo(address)

    except Exception as error:

        raise HTTPException(
            status_code=502,
            detail=str(error)
        )


@app.get("/api/v1/bitcoin/transaction/{txid}")
async def get_transaction(txid: str):

    try:
        return await provider.get_transaction(txid)

    except Exception as error:

        raise HTTPException(
            status_code=502,
            detail=str(error)
        )


@app.get("/api/v1/bitcoin/fees")
async def get_fees():

    try:
        return await provider.get_fees()

    except Exception as error:

        raise HTTPException(
            status_code=502,
            detail=str(error)
        )


@app.get("/api/v1/bitcoin/height")
async def get_height():

    try:
        return {
            "block_height": await provider.get_chain_height()
        }

    except Exception as error:

        raise HTTPException(
            status_code=502,
            detail=str(error)
        )


@app.get("/api/v1/reserve/report")
async def get_reserve_report():

    return reserve_report(
        "582485.92939085"
    )
```

Run application:

```bash
uvicorn main:app --host 127.0.0.1 --port 8000 --reload
```

API Documentation:

```text
http://127.0.0.1:8000/docs
http://127.0.0.1:8000/redoc
```

## 10. API Endpoint Registry

| Method | Endpoint | Description |
|---|---|---|
| GET | / | Project status |
| GET | /api/v1/bitcoin/address/{address} | Address information |
| GET | /api/v1/bitcoin/utxo/{address} | UTXO information |
| GET | /api/v1/bitcoin/transaction/{txid} | Transaction information |
| GET | /api/v1/bitcoin/fees | Network fee rates |
| GET | /api/v1/bitcoin/height | Current block height |
| GET | /api/v1/reserve/report | Reserve calculation |

## 11. Data Verification Parameters

```yaml
verification:
  address_validation:
    enabled: true
    validate_network: mainnet

  transaction_validation:
    enabled: true
    check_txid: true
    check_confirmations: true

  utxo_validation:
    enabled: true
    check_spent_status: true

  reserve_validation:
    enabled: true
    compare_reported_balance: true
    verify_address_ownership: required
    verify_proof_of_reserves: required

  audit:
    enabled: true
    timestamp: UTC
    immutable_record: recommended

  status:
    pending: PENDING
    verified: VERIFIED
    failed: FAILED
    unverified: UNVERIFIED
```

## 12. Repository Structure

```text
ETPC-Bitcoin-Mempool/
│
├── README.md
├── LICENSE
├── requirements.txt
├── .env.example
├── .gitignore
│
├── config/
│   ├── config.py
│   └── network.yaml
│
├── app/
│   ├── main.py
│   ├── providers.py
│   ├── reserve.py
│   │
│   ├── api/
│   │   ├── bitcoin.py
│   │   ├── mempool.py
│   │   └── reserve.py
│   │
│   ├── models/
│   │   ├── asset.py
│   │   ├── reserve.py
│   │   └── transaction.py
│   │
│   ├── services/
│   │   ├── blockchain.py
│   │   ├── verification.py
│   │   └── audit.py
│   │
│   └── database/
│       ├── connection.py
│       └── schema.py
│
├── data/
│   ├── reserve/
│   │   └── PR22NOV22.json
│   └── history/
│
├── tests/
│   ├── test_api.py
│   ├── test_reserve.py
│   └── test_bitcoin.py
│
└── docs/
    ├── API.md
    ├── ARCHITECTURE.md
    ├── SECURITY.md
    └── VERIFICATION.md
```

## 13. Environment Variables

Create `.env.example`:

```env
PROJECT_NAME=ETPC-Bitcoin-Mempool
PROJECT_ID=PR22NOV22
PROJECT_VERSION=1.0.0

BITCOIN_NETWORK=mainnet

MAX_SUPPLY_BTC=21000000
SATOSHI_PER_BTC=100000000

BITCOIN_COM_URL=https://www.bitcoin.com

MEMPOOL_API_URL=https://mempool.space/api

DATABASE_URL=sqlite:///./etpc_bitcoin.db

REQUEST_TIMEOUT=20

ENABLE_READ_ONLY=true
ENABLE_TRANSACTION_SIGNING=false
ENABLE_BROADCAST=false
```

## 14. Security Policy

- Never store private keys in the project.
- Never store wallet seed phrases.
- Never expose API credentials.
- Use HTTPS for all external API requests.
- Validate all incoming Bitcoin addresses.
- Use Decimal or integer Satoshi arithmetic.
- Maintain timestamped audit records.
- Separate reported reserves from verified reserves.
- Do not treat exchange balances as independently verified assets.
- Do not broadcast transactions without a separately authorized transaction workflow.

## 15. Reserve Record Status

| Status | Meaning |
|---|---|
| IMPORTED | Data imported into ETPC |
| PENDING | Awaiting verification |
| VERIFIED | Verification requirements completed |
| FAILED | Verification failed |
| UNVERIFIED | No independent evidence available |

Initial Record:

```yaml
record_id: PR22NOV22
organization: Binance
asset: BTC
reported_balance: 582485.92939085
source: User Provided
status: IMPORTED
onchain_verification: PENDING
proof_of_reserves: NOT_VERIFIED
```

## 16. Development Roadmap

| Version | Development |
|---|---|
| 1.0.0 | Initial README and project configuration |
| 1.0.1 | Bitcoin API integration |
| 1.0.2 | Mempool and UTXO monitoring |
| 1.0.3 | Asset Reserve Registry |
| 1.0.4 | Historical Reserve Records |
| 1.0.5 | Blockchain Verification Engine |
| 1.1.0 | Audit and Proof of Reserves |
| 1.2.0 | Multi-provider API integration |
| 2.0.0 | Production infrastructure |

## 17. Disclaimer

ETPC-Bitcoin-Mempool is an independent software project for Bitcoin blockchain data retrieval, asset record management and reserve verification.

Bitcoin.com Explorer and Mempool.space are external data providers. This project does not represent an official Bitcoin.com product, subsidiary, partnership or endorsement.

The maximum supply parameter represents Bitcoin's protocol-defined monetary limit. It does not represent the amount currently circulating or the balance held by any organization.

External reserve records are not proof of ownership, solvency or Proof of Reserves unless independently verified using appropriate on-chain evidence and ownership verification.

---

**Project:** ETPC-Bitcoin-Mempool  
**Project ID:** PR22NOV22  
**Asset:** Bitcoin (BTC)  
**Network:** Bitcoin Mainnet  
**Maximum Supply:** 21,000,000 BTC  
**Reference Currency:** USD  
**Primary Explorer:** Bitcoin.com  
**API Provider:** Bitcoin.com Explorer / Mempool.space  

**End of README**

),
  แหล่งข้อมูลและเอกสาร API
เอกสารที่ใช้เป็นฐานในการออกแบบระบบ:
- Bitcoin.com Explorer API — API สำหรับ Address, Transaction และ Block
- Bitcoin.com Explorer MCP — รองรับ MCP และการอ่านข้อมูล Blockchain
- Mempool.space REST API — API สำหรับ UTXO, Transaction และ Address
- Bitcoin.org FAQ — ข้อมูลอุปทานสูงสุด 21 ล้าน BTC

   ),
     . ข้อกำหนดสำคัญก่อนเปิดใช้งานจริง
มี 3 เรื่องที่ควรแยกให้ชัดเจน:
1. 21,000,000 BTC คือเพดานอุปทานตามกติกา Bitcoin ไม่ใช่ 21 ล้าน USD
2. 582,485.92939085 BTC เป็นข้อมูลสำรองที่นำเข้าจากรายการ Binance ที่คุณให้มา ยังไม่มีหลักฐานยืนยันยอดบน Blockchain
3. การใช้ Bitcoin.com Explorer ไม่ได้ทำให้ ETPC เป็นโครงการภายใต้การเป็นเจ้าของของ Bitcoin.com แต่เป็นการใช้บริการ Explorer ของผู้ให้บริการภายนอก
ข้อเสนอแนะสำหรับ ETPC Version 1.1: ควรเพิ่มระบบ Reserve Verification Engine เพื่อให้ทุกยอดสินทรัพย์มีแหล่งที่มา วันที่บันทึก TXID, Address, จำนวน Confirmation และหลักฐานการตรวจสอบแยกจากยอดที่รายงานโดยองค์กร

),
   Project Tags Repository ETPC-Bitcoin-Mempool

  project_tags:
  - ETPC 
  - ETPC-Bitcoin-Mempool
  - PR22NOV22
  - Bitcoin
  - BTC
  - Bitcoin-Mainnet
  - Bitcoin-Blockchain
  - Bitcoin-Explorer
  - Bitcoin-Mempool
  - Mempool-Space
  - Bitcoin-Com
  - Binance
  - Proof-of-Reserves
  - Asset-Reserve
  - Reserve-Registry
  - Blockchain-Verification
  - On-Chain-Data
  - UTXO
  - Transaction-Monitoring
  - Address-Verification
  - Python
  - FastAPI
  - REST-API
  - MCP
  - RPC
  - JSON
  - PSBT
  - Satoshi
  - Audit-Log
  - Read-Only
 ),
    Provider Tags
Provider	Tag	หน้าที่
Bitcoin.com	BITCOIN_COM	Blockchain Explorer
Mempool.space	MEMPOOL_SPACE	Mempool / UTXO / Fees
Binance	BINANCE	External Reserve Data

    ),
      README Badge Tags:
      
[![Bitcoin](https://img.shields.io/badge/Bitcoin-Mainnet-orange)](https://www.bitcoin.com/explorer/btc/)
[![Mempool](https://img.shields.io/badge/Mempool-Space-blue)](https://mempool.space/)
[![Binance](https://img.shields.io/badge/Reserve-Binance-yellow)](https://www.binance.com/)
[![Python](https://img.shields.io/badge/Python-3.12+-blue)]
[![API](https://img.shields.io/badge/API-FastAPI-green)]
[![ETPC](https://img.shields.io/badge/Project-ETPC-black)]      

),
   GitHub Topics GitHub Repository → About → Topics

   etpc
bitcoin
bitcoin-mainnet
bitcoin-mempool
bitcoin-com
mempool-space
binance
proof-of-reserves
asset-reserve
blockchain
blockchain-explorer
utxo
bitcoin-api
python
fastapi
mcp

),
  ## Bitcoin Network Signature Parameters

Bitcoin Network Signature Parameters
Parameter	Value
Project	ETPC-Bitcoin-Mempool
Project ID	PR22NOV22
Blockchain	Bitcoin
Network	Mainnet
Reference Block Height	210,000
Block Event	First Bitcoin Halving
Block Subsidy	25 BTC
Address Type	Native SegWit
Script Type	P2WPKH
Encoding	Bech32
Address Prefix	bc1q
BTC Address	bc1qc9jrpufhwhuvs5m6hp9yttw53tfugnlm9ny5r6
Signature Standard	BIP-322
Verification Mode	Message Signature
Private Key	External Wallet
Transaction Required	No
Network Fee	0 BTC for message signing

  ),
    ## README.md

# Bitcoin Block 210,000
## Network Address Signature Verification

### 1. Reference Information

```yaml
signature_reference:
  project: ETPC-Bitcoin-Mempool
  project_id: PR22NOV22

  blockchain:
    name: Bitcoin
    network: Mainnet
    reference_block: 210000
    event: First_Halving
    block_subsidy_btc: 25

  address:
    type: Native SegWit
    standard: Bech32
    script_type: P2WPKH
    prefix: bc1q

    value: bc1qc9jrpufhwhuvs5m6hp9yttw53tfugnlm9ny5r6

  signature:
    standard: BIP-322
    purpose: Address Ownership Verification
    transaction_required: false
    private_key_storage: disabled
```
### Signature Purpose

The purpose of this procedure is to establish cryptographic evidence that the signer controls the private key associated with the specified Bitcoin address.

The signature is used for:

- Bitcoin address ownership verification.
- ETPC reserve record authentication.
- Blockchain reference documentation.
- Audit trail identification.
- Digital message authentication.

### Signature Message
```text
ETPC-BITCOIN-MEMPOOL

PROJECT_ID: PR22NOV22
REFERENCE_BLOCK: 210000
NETWORK: BITCOIN_MAINNET

ADDRESS_TYPE: NATIVE_SEGWIT
SCRIPT_TYPE: P2WPKH

BTC_ADDRESS:
bc1qc9jrpufhwhuvs5m6hp9yttw53tfugnlm9ny5r6

PURPOSE:
BITCOIN_ADDRESS_OWNERSHIP_VERIFICATION

SIGNATURE_STANDARD: BIP-322
```
### Signature Parameters

| Field | Description |
|---|---|
| message | Message to be signed |
| address | Bitcoin network address |
| signature | Cryptographic signature |
| signature_type | BIP-322 |
| public_key | Public key used for verification |
| network | Bitcoin Mainnet |
| reference_block | 210000 |
| verification_result | PENDING |
| verification_timestamp | UTC timestamp |

### Python Verification Interface

```python
from dataclasses import dataclass
from datetime import datetime, timezone

@dataclass
class BitcoinSignatureRecord:

    project_id: str
    network: str
    reference_block: int
    address: str
    signature_standard: str
    message: str
    signature: str | None = None
    verification_status: str = "PENDING"

record = BitcoinSignatureRecord(
    project_id="PR22NOV22",
    network="bitcoin-mainnet",
    reference_block=210000,
    address=(
        "bc1qc9jrpufhwhuvs5m6hp9yttw53tfugnlm9ny5r6"
    ),
    signature_standard="BIP-322",
    message=(
        "ETPC-BITCOIN-MEMPOOL|"
        "PR22NOV22|BLOCK-210000"

def export_signature_request(record):

    return {
        "project_id": record.project_id,
        "network": record.network,
        "reference_block": record.reference_block,
        "address": record.address,
        "signature_standard": record.signature_standard,
        "message": record.message,
        "signature": record.signature,
        "verification_status": record.verification_status,
        "created_at": datetime.now(
            timezone.utc
        ).isoformat()
    
print(export_signature_request(record))
```
### Verification Requirements

The verification engine must check:

1. Bitcoin address format and checksum.
2. Mainnet address compatibility.
3. Signature format and encoding.
4. Cryptographic signature validity.
5. Public key correspondence with the specified address.
6. Signed message integrity.
7. Reference block metadata.

### Verification Status

```yaml
verification_status:
  PENDING:
    description: Awaiting signature

  SIGNED:
    description: Signature supplied, not yet verified

  VERIFIED:
    description: Cryptographic verification successful

  FAILED:
    description: Signature verification failed

  UNVERIFIED:
    description: No verifiable signature evidence
```

### Security Requirements

- Never request private keys from users.
- Never upload seed phrases.
- Never transmit private keys through APIs.
- Use a compatible Bitcoin wallet for BIP-322 signing.
- Verify signatures independently.
- Store only public verification evidence.
- Do not broadcast transactions as part of message signing.

### Important Notice

A valid signature proves control of the corresponding signing key at the time of signing.

It does not independently prove:
- Current BTC balance.
- Ownership of exchange-held assets.
- Historical ownership at Block 210,000.
- Proof of Reserves.
- Ownership of all assets associated with an organization.

Block 210,000 is a historical Bitcoin protocol reference and is not itself a signature authorization mechanism.
```

## ขั้นตอนการลง Signature

สำหรับ Address ที่ให้มาเป็น Native SegWit (P2WPKH) แนะนำใช้มาตรฐาน BIP-322 ซึ่งออกแบบมาสำหรับการลงลายเซ็นข้อความกับ Bitcoin Address หลายประเภท รวมถึง SegWit

ลำดับการทำงาน:

1. ETPC สร้าง Signature Request
2. ผู้ใช้เปิดคำขอใน Bitcoin Wallet ที่รองรับ BIP-322
3. Wallet ลงลายเซ็นด้วย Private Key ภายใน Wallet
4. ส่งกลับเฉพาะ Signature
5. ETPC ตรวจสอบ Signature กับ Address
6. บันทึกผล VERIFIED หรือ FAILED


**เอกสารอ้างอิง**
- [BIP-322: Generic Signed Message Format](https://github.com/bitcoin/bips/blob/master/bip-0322.mediawiki?utm_source=chatgpt.com)
- [Bitcoin Block 210,000](https://mempool.space/block/0000000000000000000000000000000000000000000000000000000000000000?utm_source=chatgpt.com)

---

### สถานะเริ่มต้นใน ETPC

| รายการ | สถานะ |
|---|---|
| BTC Address | กำหนดแล้ว |
| Network | Bitcoin Mainnet |
| Address Standard | Native SegWit |
| Reference Block | 210,000 |
| Signature Request | เตรียมข้อมูลแล้ว |
| Wallet Signature | ยังไม่ได้ลงนาม |
| Cryptographic Verification | Pending |
| ETPC Verification | Pending |

**ข้อควรระวัง:** โค้ดข้างต้นสร้างคำขอลงลายเซ็นเท่านั้น ยังไม่ได้สร้างหรือยืนยันลายเซ็นจริง ต้องใช้ Wallet ที่ควบคุม Private Key ของ Address นี้และรองรับ BIP-322

ขั้นตอนต่อไปที่แนะนำคือเพิ่มโมดูล `ETPC-Bitcoin-Signature-Verification` เข้า Version 1.1 เพื่อให้การลงนามและตรวจสอบ Address เป็นส่วนหนึ่งของระบบ ETPC อย่างเป็นทางการครับ    
  
    ),
      Signature สำหรับ Address ที่ให้มาเป็น Native SegWit (P2WPKH) แนะนำใช้มาตรฐาน BIP-322 ซึ่งออกแบบมาสำหรับการลงลายเซ็นข้อความกับ Bitcoin Address หลายประเภท รวมถึง SegWit

ลำดับการทำงาน:
1. ETPC สร้าง Signature Request
2. ผู้ใช้เปิดคำขอใน Bitcoin Wallet ที่รองรับ BIP-322
3. Wallet ลงลายเซ็นด้วย Private Key ภายใน Wallet
4. ส่งกลับเฉพาะ Signature
5. ETPC ตรวจสอบ Signature กับ Address
6. บันทึกผล VERIFIED หรือ FAILED
เอกสารอ้างอิง
- BIP-322: Generic Signed Message Format
- Bitcoin Block 210,000
สถานะเริ่มต้นใน ETPC
รายการ	สถานะ
BTC Address	กำหนดแล้ว
Network	Bitcoin Mainnet
Address Standard	Native SegWit
Reference Block	210,000
Signature Request	เตรียมข้อมูลแล้ว
Wallet Signature	ยังไม่ได้ลงนาม
Cryptographic Verification	Pending
ETPC Verification	Pending
ข้อควรระวัง: โค้ดข้างต้นสร้างคำขอลงลายเซ็นเท่านั้น ยังไม่ได้สร้างหรือยืนยันลายเซ็นจริง ต้องใช้ Wallet ที่ควบคุม Private Key ของ Address นี้และรองรับ BIP-322

 ),
   https://github.com/bitcoin/bips/blob/master/bip-0322.mediawiki?utm_source=chatgpt.com
