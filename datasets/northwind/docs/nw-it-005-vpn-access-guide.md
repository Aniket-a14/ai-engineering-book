---
id: NW-IT-005
title: VPN Access Guide
category: IT
effective_date: 2025-03-15
owner: IT Service Desk Manager
---

# VPN Access Guide

The Northwind VPN client, called NorthLink, encrypts traffic between your device and the company network.

## When you must use the VPN

- Whenever you use a network that is not a Northwind office network, including home Wi-Fi.
- Whenever you use the warehouse management system (WMS) away from a depot.
- Whenever you work from abroad under NW-HR-060.

## Getting access

Raise a Service Desk ticket in the "Network" category. Your line manager approves it. Contractors need a named sponsor, and their VPN access ends automatically after 90 days unless the sponsor renews it.

Personal devices are not eligible for VPN access unless they are enrolled as described in NW-IT-002.

## Session rules

| Setting | Value |
|---|---|
| Maximum session length | 12 hours |
| Idle timeout | 30 minutes |
| Split tunnelling | Disabled |
| MFA | Required at every connection |

After a timeout you will need to reconnect and complete MFA again.

## Troubleshooting

| Error | Meaning | What to do |
|---|---|---|
| VPN-4012 | Your device certificate has expired | Reinstall the certificate from the self-service portal |
| VPN-4031 | Account locked after failed attempts | Wait 15 minutes, as in NW-IT-001, or call the Service Desk |
| VPN-5007 | Gateway unreachable | Check your internet connection, then raise a ticket if it persists |

Certificates are valid for 12 months. The client warns you 30 days before expiry.

## Logs

VPN connection logs record the time, user and source address, not the content of your traffic. They are kept for 13 months under NW-LEG-001.
