ETPC – Bitcoin Block Data Integration Proposal

1. Project Information

Parameter| Description
Project Name| ETPC
Blockchain| Bitcoin
Network| Bitcoin Mainnet
Asset| BTC
Symbol| BTC
Data Provider| Mempool.space
API Protocol| REST API
Integration Type| Blockchain Block Data
Programming Language| Python
Framework| FastAPI
Version| 1.0.0

2. Bitcoin Block Information

ETPC proposes integrating Bitcoin block information through the Mempool.space API.

The integration will retrieve:

- Block Height
- Block Hash
- Block Timestamp
- Previous Block Hash
- Block Size
- Block Weight
- Transaction Count
- Mining Information
- Block Reward
- Total Transaction Fees

3. Mempool API Endpoints

Base URL:

https://mempool.space/api

Function| API Endpoint
Latest Block Height| /blocks/tip/height
Latest Block Hash| /blocks/tip/hash
Block Information| /block/{hash}
Block Header| /block/{hash}/header
Block Transactions| /block/{hash}/txids
Block Status| /block/{hash}/status
Recent Blocks| /blocks
Recommended Fees| /v1/fees/recommended
Mempool Statistics| /mempool

4. ETPC Block Monitoring

ETPC will use block information to monitor Bitcoin network activity and transaction confirmation status.

The system will maintain records of:

- Block confirmation
- Transaction identification (TXID)
- Transaction amount
- Network fees
- Block inclusion status
- Timestamp records

5. ETPC Commission Structure

Commission Rate: 3.00%

Example:

Item| Amount
Transaction Amount| 20.00000000 BTC
Commission Rate| 3.00%
ETPC Commission| 0.60000000 BTC
Net Amount| 19.40000000 BTC

Commission calculations are part of the ETPC project business model and are not Bitcoin network fees.

6. Integration Objective

The objective is to establish an API-based integration between ETPC and Mempool.space for accessing publicly available Bitcoin blockchain information.

ETPC does not propose modifying Bitcoin consensus rules, block validation, mining operations, or the Bitcoin protocol.

7. Technical Reference

Mempool.space API Documentation:

https://mempool.space/docs/api/rest

Project Repository:

ETPC – Bitcoin Mainnet Integration

8. Important Notice

ETPC is an independent project proposal.

This document does not imply official endorsement, partnership, approval, or affiliation with Mempool.space or Bitcoin Core.

ETPC – Bitcoin Mainnet Infrastructure

""Bitcoin" (https://img.shields.io/badge/Blockchain-Bitcoin-orange)" (https://bitcoin.org/)
["Network" (https://img.shields.io/badge/Network-Mainnet-blue)]
["Asset" (https://img.shields.io/badge/Asset-BTC-yellow)]
["Python" (https://img.shields.io/badge/Language-Python-blue)]
["API" (https://img.shields.io/badge/API-FastAPI-green)]

ETPC is an independent Bitcoin Mainnet infrastructure project focused on blockchain connectivity, transaction monitoring, UTXO management, API integration, and PSBT transaction preparation.

Project Information

- Project: ETPC
- Blockchain: Bitcoin
- Network: Bitcoin Mainnet
- Asset: BTC
- Commission Model: Proposed 3% Project Profit Commission
- API Provider: Mempool.space
- Framework: Python / FastAPI

Project Status

Independent project under development.

ETPC is not officially affiliated with or endorsed by Bitcoin Core or Bitcoin.org.

ETPC — Electronic Transaction & Payment Core

Bitcoin Blockchain Infrastructure & Transaction Management

Project Name: ETPC
Project Version: 1.0.0
Environment: Production / Mainnet
Blockchain: Bitcoin
Network: Bitcoin Mainnet
Asset: Bitcoin (BTC)
Protocol: Bitcoin P2P
API Provider: Mempool.space
Programming Language: Python
API Framework: FastAPI
Transaction Format: PSBT

---

1. Project Overview

ETPC (Electronic Transaction & Payment Core) is a blockchain infrastructure project designed to provide Bitcoin network connectivity, transaction monitoring, address verification, UTXO management, and transaction preparation.

The project provides an API-based architecture for interacting with Bitcoin Mainnet through external blockchain data providers.

Main Objectives

- Bitcoin Blockchain Connectivity
- Bitcoin Address Verification
- Transaction Monitoring
- UTXO Management
- Blockchain Data Retrieval
- Network Fee Estimation
- Transaction Preparation
- PSBT Transaction Support
- API Integration
- Financial Reporting

---

2. Blockchain Configuration

Parameter| Configuration
Blockchain| Bitcoin
Network| Mainnet
Asset| Bitcoin
Symbol| BTC
Decimal| 8
Smallest Unit| Satoshi
Total Supply Limit| 21,000,000 BTC
Consensus| Proof of Work
Protocol| Bitcoin P2P
Address Standard| Native SegWit
Encoding| Bech32
Address Prefix| bc1q

---

3. API Configuration

Parameter| Value
API Provider| Mempool.space
API Base URL| https://mempool.space/api
Framework| FastAPI
Language| Python
HTTP Protocol| HTTPS
Data Format| JSON
Authentication| API Key (if required by provider)
Transaction Format| PSBT

API Endpoints

GET /blocks/tip/height
GET /blocks/tip/hash
GET /address/{address}
GET /address/{address}/utxo
GET /tx/{txid}
GET /v1/fees/recommended

---

4. Wallet & Address Configuration

Primary Contract Account

Account Name: ETPC Primary
Network: Bitcoin Mainnet
Address Type: Native SegWit
Address:
bc1qq8dxdalmj3f89v5xm5f3y70sec9s0fa7qpesl7

Secondary Account

Account Name: ETPC Secondary
Network: Bitcoin Mainnet
Address Type: Native SegWit
Address:
bc1qc9jrpufhwhuvs5m6hp9yttw53tfugnlm9ny5r6

Reference Account

Account Name: Bitcoin Genesis Reference
Network: Bitcoin Mainnet
Address Type: Legacy P2PKH
Address:
1A1zP1eP5QGefi2DMPTfTL5SLmv7DivfNa

หมายเหตุ: ที่อยู่ข้างต้นเป็นค่าที่กำหนดไว้ในโครงการ ไม่ได้หมายความว่าระบบเป็นเจ้าของหรือควบคุมกระเป๋าเหล่านี้

---

5. Financial Distribution Model

ETPC ใช้หลักการจัดสรรผลกำไรจากโครงการที่นำโครงสร้าง ETPC ไปใช้งาน

Profit Sharing

Parameter| Value
Distribution Type| Project Profit Sharing
Profit Allocation| 3%
Calculation Base| Total Project Profit
Distribution Frequency| Annually
Distribution Schedule| Monthly Schedule
Accounting Currency| BTC / USD
Financial Reporting| Annual Report

Calculation Formula

def calculate_etpc_profit(total_profit):
    etpc_share = total_profit * 0.03
    remaining_profit = total_profit - etpc_share

    return {
        "total_profit": total_profit,
        "etpc_share": etpc_share,
        "remaining_profit": remaining_profit
    }

Important:

The 3% allocation is calculated from total project profit, not Bitcoin total supply, transaction value, or initial investment.

การจ่ายเงินจริงต้องเป็นไปตามข้อตกลงของแต่ละโครงการและตารางการจ่ายที่กำหนดไว้

---

6. Project Architecture

ETPC/
│
├── README.md
│
├── app/
│   ├── main.py
│   ├── config.py
│   │
│   ├── api/
│   │   ├── bitcoin.py
│   │   ├── address.py
│   │   ├── transaction.py
│   │   └── fees.py
│   │
│   ├── blockchain/
│   │   ├── mempool.py
│   │   ├── utxo.py
│   │   └── psbt.py
│   │
│   ├── finance/
│   │   ├── profit.py
│   │   └── distribution.py
│   │
│   └── models/
│       └── transaction.py
│
├── tests/
│
├── requirements.txt
├── .env.example
└── LICENSE

---

7. Technology Stack

Component| Technology
Backend| Python
API Framework| FastAPI
Blockchain| Bitcoin
Data Provider| Mempool.space
Transaction| PSBT
Data Format| JSON
HTTP Client| HTTPX
Validation| Pydantic
Documentation| OpenAPI
Version Control| Git

---

8. Security Standards

ETPC follows security principles for blockchain infrastructure.

- Never expose private keys.
- Never store seed phrases in source code.
- Use environment variables for credentials.
- Validate all Bitcoin addresses.
- Verify transaction IDs.
- Check UTXO availability before transaction construction.
- Require transaction signature authorization.
- Use HTTPS for external API connections.
- Maintain transaction audit logs.

API keys are authentication credentials when required by an API provider. They are not transaction fees and do not authorize spending Bitcoin.

---

9. Installation

git clone <YOUR_ETPC_REPOSITORY_URL>

cd ETPC

python -m venv venv

pip install -r requirements.txt

uvicorn app.main:app --reload

Requirements

fastapi
uvicorn
httpx
pydantic
python-dotenv

---

10. Project Development Roadmap

Phase| Development
Phase 1| Bitcoin API Integration
Phase 2| Address Verification
Phase 3| Transaction Monitoring
Phase 4| UTXO Management
Phase 5| PSBT Transaction Builder
Phase 6| Financial Reporting
Phase 7| Profit Distribution Module
Phase 8| Production Deployment

---

11. Disclaimer

ETPC is a blockchain infrastructure and transaction management project.

The project does not represent ownership of Bitcoin, guarantee investment returns, or guarantee the availability of third-party API services.

All financial allocations and distributions must be governed by documented agreements and independently verifiable accounting records.

---

Project: ETPC
Version: 1.0.0
Network: Bitcoin Mainnet
Asset: BTC
Status: Initial Development
