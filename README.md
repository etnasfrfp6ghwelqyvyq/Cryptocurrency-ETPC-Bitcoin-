<img width="1408" height="768" alt="1000021490" src="https://github.com/user-attachments/assets/bdf3b2a0-dab6-4f4f-87a9-69884cce8270" />
Mempool BTC API Provider

A Python-based Bitcoin Mainnet API Provider powered by Mempool.space.

ระบบสำหรับเชื่อมต่อ Bitcoin Blockchain ตรวจสอบ Address, UTXO, Transaction, Network Fees และเตรียมข้อมูลสำหรับการสร้างธุรกรรม Bitcoin ผ่าน API พร้อมรองรับการนำโครงสร้างหลักไปพัฒนา ต่อยอด และประยุกต์ใช้ในโครงการเชิงพาณิชย์

---

1. Project Information

Parameter| Value
Project Name| Mempool BTC API Provider
Version| 1.0.0
Blockchain| Bitcoin
Network| Mainnet
Asset| BTC
Symbol| BTC
Protocol| Bitcoin P2P
API Provider| Mempool.space
Programming Language| Python
API Framework| FastAPI
Transaction Format| PSBT
Address Standard| Native SegWit
Script Type| P2WPKH
Unit| BTC / Satoshi
Project Development Partnership| Supported
Profit Sharing Rate| 3%

2. Bitcoin Network Configuration

network:
  name: Bitcoin
  environment: Mainnet
  symbol: BTC
  protocol: Bitcoin P2P
  consensus: Proof of Work

address:
  standard: Native SegWit
  encoding: Bech32
  prefix: bc1q
  script_type: P2WPKH

transaction:
  format: PSBT
  signing: Digital Signature
  broadcast: Mempool API

3. Wallet Information

Source Address

Parameter| Value
Role| Source Wallet
Network| Bitcoin Mainnet
Address| "bc1qq8dxdalmj3f89v5xm5f3y70sec9s0fa7qpesl7"
Address Type| Native SegWit
Asset| BTC

Destination Address

Parameter| Value
Role| Recipient Wallet
Network| Bitcoin Mainnet
Address| "bc1qc9jrpufhwhuvs5m6hp9yttw53tfugnlm9ny5r6"
Address Type| Native SegWit
Asset| BTC

4. Transfer Information

Parameter| Value
Transfer Amount| 34.13625746 BTC
Satoshi| 3,413,625,746
Asset| BTC
Network| Bitcoin Mainnet
Network Fee| Dynamic
Change Output| Remaining UTXO
Confirmation| Blockchain Confirmation

หมายเหตุ: จำนวนเงินเป็นค่าที่กำหนดไว้สำหรับการเตรียมธุรกรรม ไม่ใช่ยอดคงเหลือที่ได้รับการยืนยัน

5. API Provider

Base URL:

https://mempool.space/api

API Endpoints

Endpoint| Method| Description
"/address/{address}"| GET| Address Information
"/address/{address}/utxo"| GET| UTXO Information
"/address/{address}/txs"| GET| Transaction History
"/v1/fees/recommended"| GET| Network Fee
"/tx/{txid}"| GET| Transaction Details
"/tx"| POST| Broadcast Signed Transaction

Public API ไม่จำเป็นต้องใช้ API Key สำหรับ Endpoint ทั่วไป ทั้งนี้ควรตรวจสอบข้อจำกัดการใช้งานของผู้ให้บริการ

6. API Authentication

ระบบสามารถสร้าง API Key ของแอปพลิเคชันเองเพื่อควบคุมการเข้าถึง API Provider

APP_API_KEY=YOUR_CUSTOM_API_KEY
MEMPOOL_API=https://mempool.space/api
NETWORK=mainnet

ข้อกำหนดด้านความปลอดภัย:

- ไม่เผยแพร่ API Secret
- ไม่เก็บ Private Key ใน GitHub
- ไม่เผยแพร่ Seed Phrase
- ใช้ Environment Variables
- ใช้ HTTPS

7. Transaction Architecture

GitHub Repository
       |
       v
Python API Provider
       |
       v
Mempool.space API
       |
       v
Bitcoin Mainnet
       |
       v
Address Validation
       |
       v
UTXO Verification
       |
       v
Transaction Builder
       |
       v
PSBT Generation
       |
       v
Hardware Wallet Signing
       |
       v
Signed Raw Transaction
       |
       v
Mempool Broadcast
       |
       v
Transaction ID
       |
       v
Blockchain Confirmation

8. Transaction Signing

PSBT (Partially Signed Bitcoin Transaction) เป็นรูปแบบข้อมูลสำหรับสร้างและลงลายเซ็นธุรกรรม Bitcoin

Signing Requirements:

- Valid UTXO
- Correct Input Script
- Matching Wallet Private Key
- Transaction Fee
- Valid Output Script
- Digital Signature

Private Key ต้องอยู่ภายใน Wallet ที่ผู้ใช้ควบคุม

9. Network Fee

ค่าธรรมเนียม Bitcoin คำนวณตามขนาดธุรกรรมและอัตรา sat/vB

Transaction Fee = Virtual Size × Fee Rate

Unit = sat/vB

ค่าธรรมเนียมจริงขึ้นอยู่กับสภาพเครือข่ายและจำนวน Input/Output

---

10. Project Development Partnership

10.1 Partnership Overview

โครงสร้างหลัก Mempool BTC API Provider สามารถนำไปใช้เป็นพื้นฐานสำหรับการพัฒนาโครงการใหม่ การต่อยอดระบบ การสร้างผลิตภัณฑ์ การให้บริการ และการดำเนินธุรกิจในรูปแบบต่าง ๆ

โครงการที่นำโครงสร้างหลักไปใช้เพื่อดำเนินงานเชิงพาณิชย์และสร้างผลกำไร อยู่ภายใต้ข้อกำหนดการแบ่งปันผลกำไรตามข้อตกลงของโครงการ

Partnership Configuration

Parameter| Value
Partnership Model| Project Development Partnership
Main Structure| Mempool BTC API Provider
Development| Extension and Integration
Application| Commercial Projects
Profit Sharing| 3%
Calculation Basis| Net Project Profit
Reporting Frequency| Monthly
Accounting Summary| Annually
Audit| Financial Record Verification
Agreement| Project Partnership Agreement

10.2 Universal Project Profit Sharing

อัตราส่วนแบ่งผลกำไรมาตรฐาน: 3%

โครงการที่นำโครงสร้างหลักไปพัฒนาต่อยอดและสร้างผลกำไร จะจัดสรรส่วนแบ่งผลกำไร 3% ให้แก่เจ้าของโครงสร้างหลักตามข้อตกลงการเป็นหุ้นส่วนของแต่ละโครงการ

หลักเกณฑ์:

1. คำนวณจากกำไรสุทธิของโครงการ ไม่ใช่เงินลงทุนทั้งหมด
2. คิดแยกตามผลประกอบการของแต่ละโครงการ
3. จัดทำรายงานผลกำไรเป็นรายเดือน
4. สรุปส่วนแบ่งผลกำไรเป็นรายปี
5. เก็บหลักฐานรายรับ รายจ่าย และรายการคำนวณ
6. ตรวจสอบย้อนหลังได้
7. กำหนดรอบการชำระเงินในสัญญาของแต่ละโครงการ

หมายเหตุ: ส่วนแบ่งกำไร 3% เป็นสิทธิตามข้อตกลง ไม่ใช่การถือหุ้นในบริษัทหรือสิทธิออกเสียง 3% โดยอัตโนมัติ

10.3 Monthly Profit Sharing

กำหนดให้แต่ละโครงการจัดทำบัญชีผลประกอบการรายเดือน

Month| Project Net Profit| Profit Share 3%
January| Actual Profit| Profit × 0.03
February| Actual Profit| Profit × 0.03
March| Actual Profit| Profit × 0.03
April| Actual Profit| Profit × 0.03
May| Actual Profit| Profit × 0.03
June| Actual Profit| Profit × 0.03
July| Actual Profit| Profit × 0.03
August| Actual Profit| Profit × 0.03
September| Actual Profit| Profit × 0.03
October| Actual Profit| Profit × 0.03
November| Actual Profit| Profit × 0.03
December| Actual Profit| Profit × 0.03

ตัวเลขจริงจะถูกบันทึกจากผลประกอบการของแต่ละเดือน

10.4 Annual Profit Sharing

เมื่อสิ้นสุดปีบัญชี ให้รวบรวมผลกำไรสุทธิของทั้ง 12 เดือน และคำนวณส่วนแบ่ง 3%

Parameter| Calculation
Annual Net Profit| Sum of 12 Monthly Net Profits
Profit Sharing Rate| 3%
Annual Profit Share| Annual Net Profit × 0.03
Remaining Profit| Annual Net Profit − Annual Profit Share
Annual Report| Required

Calculation Example

สมมติโครงการมีกำไรสุทธิเดือนละ 1,000,000 USD

Period| Net Profit| 3% Share
Monthly| 1,000,000 USD| 30,000 USD
Quarterly| 3,000,000 USD| 90,000 USD
Annual| 12,000,000 USD| 360,000 USD

ตัวอย่างนี้เป็นการจำลองกรณีที่กำไรเท่ากันทุกเดือน ไม่ใช่ผลประกอบการจริง

10.5 Python Profit Sharing Engine

ไฟล์ "services/project_fee.py"

from decimal import Decimal, ROUND_HALF_UP

PROFIT_SHARING_RATE = Decimal("0.03")


def calculate_profit_share(net_profit):
    profit = Decimal(str(net_profit))

    if profit < 0:
        raise ValueError("Net profit cannot be negative.")

    share = (profit * PROFIT_SHARING_RATE).quantize(
        Decimal("0.01"),
        rounding=ROUND_HALF_UP
    )

    remaining = profit - share

    return {
        "net_profit": str(profit),
        "profit_sharing_rate": "3%",
        "profit_share": str(share),
        "remaining_profit": str(remaining)
    }


def calculate_annual_profit(monthly_profits):
    if len(monthly_profits) != 12:
        raise ValueError("Exactly 12 monthly entries are required.")

    monthly_results = []
    annual_profit = Decimal("0")
    annual_share = Decimal("0")

    for month, profit in enumerate(monthly_profits, start=1):
        result = calculate_profit_share(profit)

        annual_profit += Decimal(result["net_profit"])
        annual_share += Decimal(result["profit_share"])

        monthly_results.append({
            "month": month,
            **result
        })

    return {
        "annual_net_profit": str(annual_profit),
        "profit_sharing_rate": "3%",
        "annual_profit_share": str(annual_share),
        "remaining_profit": str(
            annual_profit - annual_share
        ),
        "monthly_reports": monthly_results
    }


if __name__ == "__main__":
    profits = [1000000] * 12

    report = calculate_annual_profit(profits)

    print(report)

10.6 Financial Reporting

ทุกโครงการต้องจัดทำรายงานทางการเงินเพื่อให้สามารถตรวจสอบส่วนแบ่งกำไรได้

Report| Frequency| Description
Revenue Report| Monthly| รายงานรายรับ
Expense Report| Monthly| รายงานค่าใช้จ่าย
Net Profit Report| Monthly| รายงานกำไรสุทธิ
Profit Share Report| Monthly| รายงานส่วนแบ่ง 3%
Annual Financial Report| Annually| งบสรุปประจำปี
Partnership Statement| Annually| สรุปส่วนแบ่งของหุ้นส่วน

10.7 Profit Calculation Policy

เพื่อให้การคำนวณมีมาตรฐานเดียวกัน ให้กำหนดหลักการดังนี้

Net Project Profit =
Recognized Project Revenue
- Operating Expenses
- Other Approved Project Expenses
- Applicable Taxes

Project Profit Share =
Net Project Profit × 3%

Remaining Project Profit =
Net Project Profit - Project Profit Share

ข้อกำหนดเพิ่มเติม:

- ใช้หลักเกณฑ์บัญชีที่ตกลงกันสำหรับทุกโครงการ
- ไม่รวมเงินลงทุนหรือเงินกู้เป็นรายได้จากการดำเนินงาน
- ไม่คิดส่วนแบ่งจากเงินต้นที่ได้รับคืน
- หากเดือนใดไม่มีผลกำไร จะไม่มีส่วนแบ่งกำไรจากเดือนนั้น
- การชดเชยผลขาดทุนสะสมระหว่างเดือนหรือปีต้องระบุไว้ในสัญญา
- การปรับปรุงบัญชีและการจ่ายส่วนแบ่งต้องมีหลักฐานรองรับ

---

11. Python Dependencies

fastapi
uvicorn
requests
python-dotenv

ติดตั้ง:

pip install -r requirements.txt

12. Repository Structure

mempool-btc-provider/
│
├── README.md
├── requirements.txt
├── .env.example
├── .gitignore
│
├── app.py
├── config.py
│
├── services/
│   ├── bitcoin.py
│   ├── address.py
│   ├── utxo.py
│   ├── transaction.py
│   ├── signing.py
│   ├── broadcast.py
│   ├── project_fee.py
│   ├── project_manager.py
│   └── financial_report.py
│
├── models/
│   ├── project.py
│   ├── partnership.py
│   └── financial.py
│
├── database/
│   ├── connection.py
│   └── schema.sql
│
├── reports/
│   ├── monthly/
│   └── annual/
│
└── tests/
    ├── test_api.py
    ├── test_project_fee.py
    └── test_financial_report.py

13. Project Management System

ระบบจัดการโครงการรองรับการบันทึกข้อมูลและติดตามสถานะของแต่ละโครงการ

Parameter| Description
Project ID| รหัสโครงการ
Project Name| ชื่อโครงการ
Project Owner| เจ้าของโครงการ
Development Partner| หุ้นส่วนพัฒนา
Project Status| สถานะโครงการ
Investment Capital| เงินลงทุน
Project Revenue| รายได้
Operating Expenses| ค่าใช้จ่าย
Net Profit| กำไรสุทธิ
Profit Sharing Rate| 3%
Monthly Profit Share| ส่วนแบ่งรายเดือน
Annual Profit Share| ส่วนแบ่งรายปี
Payment Status| สถานะการชำระเงิน

13.1 Project Lifecycle

Project Registration
        |
        v
Structure Licensing / Agreement
        |
        v
Project Development
        |
        v
Commercial Operation
        |
        v
Revenue Generation
        |
        v
Financial Accounting
        |
        v
Monthly Profit Calculation
        |
        v
3% Profit Sharing
        |
        v
Annual Financial Summary
        |
        v
Audit and Reconciliation

14. Security

- Never commit private keys.
- Never publish wallet recovery phrases.
- Verify recipient addresses before signing.
- Verify UTXO ownership and availability.
- Validate transaction amounts and fees.
- Review PSBT before hardware-wallet approval.
- Broadcast only fully signed transactions.
- Keep ".env" excluded from GitHub.
- Commit ".env.example" without real secrets.
- Protect financial reports and partnership records.
- Restrict access to project accounting information.
- Maintain transaction and payment audit logs.

15. Official Resources

- Mempool: https://mempool.space/
- Mempool API Documentation: https://mempool.space/docs/api/rest
- Mempool GitHub: https://github.com/mempool/mempool
- Bitcoin Developer Documentation: https://developer.bitcoin.org/
- Bitcoin Core: https://bitcoincore.org/

16. Project Status

Component| Status
Bitcoin Mainnet Configuration| Defined
Address Configuration| Defined
Mempool API Integration| Planned
UTXO Verification| Planned
Fee Estimation| Planned
PSBT Generation| Planned
Hardware Wallet Signing| Planned
Transaction Broadcast| Planned
TXID Verification| Planned
Project Development Partnership| Defined
Profit Sharing Rate 3%| Defined
Monthly Profit Calculation| Prototype
Annual Profit Calculation| Prototype
Project Management System| Planned
Financial Reporting| Planned
Partnership Payment Tracking| Planned
Audit and Reconciliation| Planned

---

Project Summary

Category| Configuration
Project| Mempool BTC API Provider
Blockchain| Bitcoin Mainnet
Asset| BTC
Address Standard| Native SegWit
API Provider| Mempool.space
Programming Language| Python
API Framework| FastAPI
Development Model| Project Development Partnership
Profit Sharing| 3% of Net Project Profit
Reporting| Monthly and Annual
Version| 1.0.0

Core Principle:17. Core Principles

17.1 Infrastructure Development

โครงสร้างหลักได้รับการออกแบบให้สามารถนำไปพัฒนา ต่อยอด ปรับปรุง และประยุกต์ใช้กับโครงการอื่นได้ โดยคำนึงถึงความมั่นคง ความปลอดภัย และความสามารถในการขยายระบบ

17.2 Open Development

สนับสนุนการพัฒนาและการเชื่อมต่อระบบผ่าน API และมาตรฐานทางเทคนิคที่ตรวจสอบได้

17.3 Project Partnership

เปิดโอกาสให้บุคคล บริษัท และองค์กรนำโครงสร้างหลักไปพัฒนาเป็นโครงการหรือบริการเชิงพาณิชย์ ภายใต้ข้อตกลงการใช้งานและการเป็นหุ้นส่วน

17.4 Profit Sharing — 3%

โครงการที่นำโครงสร้างหลักไปใช้และสร้างผลกำไร ต้องจัดสรรส่วนแบ่งกำไรสุทธิ 3% ให้แก่เจ้าของโครงสร้างหลักตามข้อตกลงของแต่ละโครงการ

17.5 Monthly and Annual Accountability

ทุกโครงการต้องจัดทำรายงานรายได้ ค่าใช้จ่าย กำไรสุทธิ และส่วนแบ่งกำไรเป็นรายเดือน พร้อมสรุปบัญชีประจำปี

17.6 Transparency

ข้อมูลทางการเงินและการคำนวณส่วนแบ่งกำไรต้องมีหลักฐานประกอบ สามารถตรวจสอบและกระทบยอดย้อนหลังได้

17.7 Security and Asset Protection

ให้ความสำคัญกับการรักษาความปลอดภัยของสินทรัพย์ ข้อมูลส่วนบุคคล API Credentials และ Private Keys

17.8 Sustainable Development

ส่งเสริมการพัฒนาโครงการในระยะยาว โดยนำผลประโยชน์จากการดำเนินงานกลับมาสนับสนุนการปรับปรุงและขยายโครงสร้างหลัก

17.9 Independent Project Management

แต่ละโครงการสามารถบริหารจัดการและดำเนินงานอย่างเป็นอิสระ โดยมีข้อตกลงและหลักเกณฑ์ส่วนแบ่งกำไรที่ชัดเจน

17.10 Long-Term Cooperation

มุ่งสร้างความร่วมมือระหว่างเจ้าของโครงสร้างหลักและผู้พัฒนาโครงการ เพื่อให้เกิดการเติบโตและประโยชน์ร่วมกันในระยะยาว

---

Foundational Principle

Build the infrastructure once, extend it across multiple projects, and establish sustainable partnerships through transparent operations and a standardized 3% net-profit-sharing agreement.

The main infrastructure may be extended and applied to multiple projects. Each participating commercial project shall allocate 3% of its agreed net project profit to the main infrastructure owner under a documented partnership agreement.

All project financial records, monthly profit calculations, annual statements, and profit-sharing payments must be documented and auditable.
