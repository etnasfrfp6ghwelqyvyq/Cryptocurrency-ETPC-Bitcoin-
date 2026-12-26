import os

ETPC_CONFIG = {
    "PROJECT_NAME": "ETPC",
    "PROJECT_VERSION": "1.0.0",

    "BLOCKCHAIN": "Bitcoin",
    "NETWORK": "mainnet",
    "ASSET": "BTC",
    "SYMBOL": "BTC",

    "PAYMENT_PROVIDER": "CoinPayments",

    "INVOICE_ID": (
        "10e95c37-0dee-4f8c-a4b9-72e3f387afdb"
  
    "INVOICE_URL": (
        "https://a-checkout.coinpayments.net/checkout/"
        "?invoice-id=10e95c37-0dee-4f8c-a4b9-72e3f387afdb"
        "&currency-id=1"
  
    "INVOICE_AMOUNT_USD": "100000.00",
    "PAYMENT_AMOUNT_BTC": "2.05693999",

    # Reference address ของ ETPC
    "REFERENCE_ADDRESS":
        "1A1zP1eP5QGefi2DMPTfTL5SLmv7DivfNa",

    # ต้องตรวจสอบที่อยู่เต็มจาก CoinPayments
    "PAYMENT_DESTINATION": None,

    "ADDRESS_TYPE": "P2PKH",
    "PAYMENT_STATUS": "PENDING_VERIFICATION",

    "CONFIRMATION_REQUIRED": 6,

    # ปลายทางระบบแจ้งเตือนของ ETPC
    "NOTIFICATION_URL": os.getenv(
        "ETPC_NOTIFICATION_URL"

    # CoinPayments API credentials
    "CLIENT_ID": os.getenv("CPS_CLIENT_ID"),
    "CLIENT_SECRET": os.getenv("CPS_CLIENT_SECRET"),

      }Python Payment Notification API
          pip install fastapi uvicorn httpx python-dotenv coinpayments
          main.py import os
import json
import hashlib
import httpx

from datetime import datetime, timezone
from fastapi import FastAPI, Request, HTTPException
from dotenv import load_dotenv

from coinpayments import verify_webhook

load_dotenv()

app = FastAPI(
    title="ETPC BTC Payment Notification API",
    version="1.0.0"

INVOICE_ID = (
    "10e95c37-0dee-4f8c-a4b9-72e3f387afdb"

REFERENCE_ADDRESS = (
    "1A1zP1eP5QGefi2DMPTfTL5SLmv7DivfNa"

EXPECTED_BTC = "2.05693999"

CLIENT_SECRET = os.getenv("CPS_CLIENT_SECRET")
CLIENT_ID = os.getenv("CPS_CLIENT_ID")

NOTIFICATION_URL = os.getenv(
    "ETPC_NOTIFICATION_URL"

PROCESSED_EVENTS = set(#NXkFLJgPQNyJyZUVS7r1hxy@2612264)


def create_payment_record(payload):

    return {
        "project": "ETPC",
        "type": "BTC_PAYMENT_NOTIFICATION",

        "invoice_id": INVOICE_ID,

        "asset": "BTC",
        "network": "Bitcoin Mainnet",

        "expected_amount": EXPECTED_BTC,

        "reference_address": REFERENCE_ADDRESS,

        "transaction_id": payload.get(
            "transactionId"
        
        "block_height": payload.get(
            "blockHeight"
      
        "confirmations": payload.get(
            "confirmations", 0
        
        "payment_status": "PENDING_VERIFICATION",

        "timestamp": datetime.now(
            timezone.utc
        ).isoformat(),

        "tags": [
            "ETPC",
            "BTC",
            "BITCOIN_MAINNET",
            "PAYMENT",
            "COINPAYMENTS",
            "PAYMENT_NOTIFICATION"
  
async def notify_etpc(record):

    if not NOTIFICATION_URL:
        return {
            "sent": False,
            "reason": "Notification URL not configured"
        
    async with httpx.AsyncClient(
        timeout=20
    ) as client:

        response = await client.post(
            NOTIFICATION_URL,
            json=record
        
        response.raise_for_status()

        return {
            "sent": True,
            "http_status": response.status_code
        
@app.get("/")

async def health():

    return {
        "service": "ETPC BTC Payment API",
        "network": "Bitcoin Mainnet",
        "status": "ONLINE"
    
@app.post("/api/v1/payment/notify")

async def manual_notification(request: Request):

    payload = await request.json()

    if payload.get("invoice_id") != INVOICE_ID:
        raise HTTPException(
            status_code=400,
            detail="Invalid Invoice ID"
        
    record = create_payment_record(payload)

    result = await notify_etpc(record)

    return {
        "success": True,
        "payment": record,
        "notification": result
    
@app.post("/api/v1/webhooks/coinpayments")

async def coinpayments_webhook(request: Request):

    if not CLIENT_SECRET:
        raise HTTPException(
            status_code=500,
            detail="CoinPayments secret not configured"
        
    raw_body = await request.body()

    verification = verify_webhook(
        method="POST",
        url=str(request.url),
        raw_body=raw_body,
        headers=dict(request.headers),
        client_secret=CLIENT_SECRET,
        expected_client_id=CLIENT_ID,
        max_age_seconds=300
    
    if not verification.ok:
        raise HTTPException(
            status_code=401,
            detail="Invalid webhook signature"
        
    payload = json.loads(raw_body)

    event_id = payload.get("id")

    if not event_id:
        raise HTTPException(
            status_code=400,
            detail="Missing event ID"
        
    if event_id in PROCESSED_EVENTS:
        return {
            "success": True,
            "duplicate": True
        
    invoice = payload.get("invoice", {})

    if invoice.get("id") != INVOICE_ID:
        raise HTTPException(
            status_code=400,
            detail="Invoice ID mismatch"
        
    record = create_payment_record({
        "transactionId": None,
        "blockHeight": None,
        "confirmations": 0
    
    record["event_id"] = event_id
    record["event_type"] = payload.get("type")

    # รับรองสถานะจากเหตุการณ์ปลายทางเท่านั้น
    if payload.get("type") == "InvoiceCompleted":
        record["payment_status"] = (
            "COINPAYMENTS_COMPLETED"
        
    elif payload.get("type") == "InvoicePaid":
        record["payment_status"] = (
            "PAYMENT_DETECTED"
        
    else:
        record["payment_status"] = (
            "PAYMENT_PENDING"
        
    await notify_etpc(record)

    PROCESSED_EVENTS.add(event_id)

    return {
        "success": True,
        "event_id": event_id,
        "payment_status": record["payment_status"]

          Environment .env
          CPS_CLIENT_ID=YOUR_COINPAYMENTS_CLIENT_ID
CPS_CLIENT_SECRET=YOUR_COINPAYMENTS_CLIENT_SECRET

ETPC_NOTIFICATION_URL=https://your-domain.com/api/etpc/notify
          
          Python:import requests

API_URL = "http://127.0.0.1:8000/api/v1/payment/notify"

payload = {
    "invoice_id": "10e95c37-0dee-4f8c-a4b9-72e3f387afdb",
    "transactionId": None,
    "blockHeight": None,
    "confirmations": 0

response = requests.post(
    API_URL,
    json=payload,
    timeout=20

print(response.status_code)
print(response.json(uvicorn main:app --host 0.0.0.0 --port 8000)
          ETPC – Bitcoin Payment Notification & Verification

This document has been prepared to establish a structured Bitcoin payment notification and verification process for the ETPC project through CoinPayments and the Bitcoin Mainnet network.

All payment information, invoice references, wallet addresses, transaction identifiers, and blockchain confirmation records shall be subject to verification before being recognized as completed.

The designated reference address is:

"1A1zP1eP5QGefi2DMPTfTL5SLmv7DivfNa"

The payment amount specified in the invoice is 2.05693999 BTC, equivalent to the invoice value of USD 100,000.00.

ETPC recognizes that payment notification, invoice confirmation, and blockchain settlement are separate processes. No payment shall be considered completed until the receiving address, transaction details, and required confirmations have been independently verified.

Project: ETPC
Network: Bitcoin Mainnet
Payment Provider: CoinPayments
Payment Asset: BTC
Document Status: Prepared for Verification
Transaction Status: Pending Verification

Thank you for your cooperation and support.

ETPC – Bitcoin Infrastructure & Payment Operations

Transparency • Verification • Accountability
