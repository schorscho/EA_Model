---
id: technology-product
name: Technology product
kind: object
master: servicenow-cmdb
consumers: [leanix, archer]
identifier: global technology product id (the ServiceNow product model sys_id)
design_ref: "design.md#d4-object-types-and-mastership"
status: target
---

# Technology product

## Definition

A software or hardware product, in a given version or model, that is used to build or
run applications: the ArchiMate system software or device type. It is the catalog entry,
not the installed instance (that is an infrastructure CI, `infrastructure-ci`,
planned (run 2)). Discovered and licensed in ServiceNow (D4, D9.1).

## Global key

- `identifier`: the global technology product id. **ServiceNow CMDB issues it** as the
  product model `sys_id` (D1.5). No other tool creates technology products (D2).
- Consumers store the global id in a read-only field:

| Consumer | Field that holds the global id |
|---|---|
| leanix | to be confirmed, Q10 (external id on the IT Component fact sheet, set by the connector, A9) |
| archer | to be confirmed, Q3 (A14) |

## Key attributes

| Attribute | Type | Master | Notes |
|---|---|---|---|
| Global technology product id | id | servicenow-cmdb | See "Global key". |
| Name and version | text | servicenow-cmdb | |
| Product type | enum (software, hardware) | servicenow-cmdb | Decides the native table and fact sheet subtype. |
| Vendor | relationship | servicenow-cmdb | See [technology-product-from-vendor](../relationships/technology-product-from-vendor.md). |
| Vendor lifecycle dates (end of support) | dates | servicenow-cmdb | Not an exception for now. Whether they come from ServiceNow or the LeanIX reference catalog depends on SAM use (D6, Q9, A10). |
| <a id="e3"></a>Technology standard status | enum (e.g. approved, tolerated, phase-out) | leanix | **Exception E3** (D6). The standards board decides in LeanIX. Read-only in ServiceNow. |
| Technology category | relationship | leanix | **Exception E3** (D6). Relationship `technology-product-in-category`, planned (run 2). |

## Lifecycle

The product record appears in ServiceNow through Discovery and/or SAM/HAM (A10). LeanIX
receives it read-only and adds the standard decision (E3), which flows back to ServiceNow.
Retirement is set in ServiceNow and mirrored by consumers (D7).

## Native representation

| Tool | Native concept | Notes |
|---|---|---|
| servicenow-cmdb (master) | Product model: `cmdb_software_product_model` (software), `cmdb_hardware_product_model` (hardware) | 4.2; whether product models are maintained here is unverified, see A10, Q9. |
| leanix | IT Component fact sheet (software or hardware) | 4.1, 4.2; unverified, see A9, A12. |
| archer | IT asset catalog record | 4.4; which record type is used is unverified, see A14. |

## Relationships

- [application-uses-technology-product](../relationships/application-uses-technology-product.md)
- [technology-product-from-vendor](../relationships/technology-product-from-vendor.md)
- planned (run 2): ci-instance-of-technology-product, technology-product-in-category
