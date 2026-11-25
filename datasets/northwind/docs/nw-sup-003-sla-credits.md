---
id: NW-SUP-003
title: Service-Level Credits
category: Support
effective_date: 2025-03-15
owner: Head of Customer Operations
---

# Service-Level Credits

When Northwind Logistics misses the on-time delivery target for a service in a calendar month, the customer may receive a service credit. The targets are in NW-OPS-002.

## How the credit is calculated

Compare the customer's monthly on-time performance for a service with the target for that service. The base credit is a percentage of that month's shipping charges for the service.

| Shortfall below target | Base credit |
|---|---|
| Up to 1.0 percentage point | No credit |
| More than 1.0 and up to 3.0 percentage points | 5% |
| More than 3.0 percentage points | 10% |

The base credit is then multiplied by the customer's tier multiplier. The total credit is capped at 20% of that month's charges for the service.

| Tier | Multiplier |
|---|---|
| Bronze | 1.0 |
| Silver | 1.0 |
| Gold | 1.5 |
| Platinum | 2.0 |

For example, a Gold customer with Standard on-time performance of 91% in a normal month (target 96%) has a shortfall of 5 points. The base credit is 10%, multiplied by 1.5, giving a credit of 15%.

## Claiming

The customer must claim within 30 days of the end of the month. Credits are applied to the next invoice (see NW-FIN-003) and are never paid in cash.

## When no credit is due

No credit is due where the delay is caused by:

- an incorrect or incomplete address supplied by the customer;
- a refused delivery;
- force majeure, such as severe weather or a national strike;
- a hazardous goods consignment declared late (NW-OPS-005).

## Peak season

In peak season the targets are reduced as set out in NW-OPS-007, and credits are calculated against the reduced figures.

## Not covered

A credit is not compensation for loss or damage. Those cases go through NW-SUP-005.
