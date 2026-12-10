---
id: vendor
name: Vendor
kind: object
master: servicenow
consumers: [leanix, archer, clarity]
identifier: global vendor id (the ServiceNow company sys_id)
design_ref: "design.md#d4-object-types-and-mastership"
status: target
---

# Vendor

## Definition

A legal entity that supplies technology products or services to the organisation. It
is the shared reference for contracts, product models and incidents (D4). Contract
metadata is not part of this object; it sits in `third-party-engagement`
(planned (run 2), Q12).

## Origin and global key

- **External origin: ERP/procurement** (A7, Q1). The feed into ServiceNow is outside
  the model (D1.10).
- **In-model master: ServiceNow**, the distribution point for the six tools (D1.10).
- `identifier`: the global vendor id. **ServiceNow issues it** as the company `sys_id`
  (D1.5). No other of the six tools creates vendors (D2).
- Consumers store the global id in a read-only field:

| Consumer | Field that holds the global id |
|---|---|
| leanix | to be confirmed, Q3 (external id on the Provider fact sheet) |
| archer | to be confirmed, Q3 (A14) |
| clarity | not stored until Q1 decides: Clarity is fed from ERP (external, A7) |

## Key attributes

| Attribute | Type | Master | Notes |
|---|---|---|---|
| Global vendor id | id | servicenow | See "Origin and global key". |
| Legal name | text | servicenow | Value originates in ERP (A7). |
| Status | enum (active, inactive) | servicenow | Consumers mirror it; deletes are never propagated (D7). |

## Lifecycle

Created in ERP/procurement, received by ServiceNow, distributed to LeanIX and Archer.
Clarity keeps its own ERP feed until Q1 is answered (D8).

## Native representation

| Tool | Native concept | Notes |
|---|---|---|
| servicenow (master) | Company (`core_company`) flagged as vendor/manufacturer | Origin feed unverified, see A7. |
| leanix | Provider fact sheet | Consumer of vendor (D10, 4.1); unverified, see A12. |
| archer | Third-party profile record | 4.4; unverified, see A14. |
| clarity | Vendor or company reference | Fed from ERP (external, A7); native concept unverified, see A6, Q3. |

## Relationships

- [technology-product-from-vendor](../relationships/technology-product-from-vendor.md)
- [risk-affects-object](../relationships/risk-affects-object.md)
- planned (run 2): finding-raised-on-object, engagement-covers-vendor-service
