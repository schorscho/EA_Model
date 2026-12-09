---
id: technology-product-from-vendor
name: Technology product from vendor
kind: relationship
from: technology-product
to: vendor
cardinality: "n:1"
master: servicenow-cmdb
design_ref: "design.md#d5-relationship-types-and-mastership"
status: target
---

# Technology product from vendor

## Meaning

The vendor manufactures or publishes the technology product (D5). The relationship is
mastered in ServiceNow CMDB together with the product record; the vendor itself is
mastered in ServiceNow (`servicenow`).

Consumed by: leanix, through `servicenow-cmdb-to-leanix-technology` (wave 1;
integration file planned (run 2)). See the relationship table in
[matrix.md](../mastership/matrix.md).

## Native representation

| Tool | Native concept | Notes |
|---|---|---|
| servicenow-cmdb (master) | Manufacturer/publisher reference from the product model to the company record (`core_company`) | Unverified, see A10. |
| leanix | Relation between IT Component and Provider fact sheets | 4.1, D10; unverified, see A9, A12. |
