---
type: odoo_invoice
status: done
customer_name: Tasneem
invoice_date: '2026-03-09'
lines:
- product: website
  quantity: 1
  price_unit: 1000.0
approved_at: '2026-03-09'
customer_id: 9
odoo_invoice_id: 4
odoo_invoice_ref: INV/2026/00003
completed_at: '2026-03-09T12:33:42Z'
---
# Invoice Review

**Customer**: Tasneem
**Date**: 2026-03-09

## Line Items

- CHANGE_ME x 1 @ $1000.00

**Estimated Total**: $1000.00

---

## How to use:

## 1. Copy this file to vault/Approved/

## 2. Rename it to ODOO*INVOICE*<date>\_<name>.md

## 3. Replace all CHANGE_ME with your values

## 4. Run: uv run python -m backend.orchestrator

## 5. Customer is auto-created in Odoo if not exists

## 6. File moves to vault/Done/ when processed
