---
id: NW-IT-001
title: Password and Authentication Standard
category: IT
effective_date: 2025-06-01
owner: IT Security Lead
---

# Password and Authentication Standard

This standard applies to every account used to access Northwind Logistics systems, including contractors' accounts.

## Passwords

- Passwords must be at least 14 characters long. Long passphrases made of unrelated words are encouraged.
- Passwords are not rotated on a schedule. They must be changed immediately if you suspect they have been exposed.
- You may not reuse any of your last 12 passwords.
- Passwords must never be shared, written on paper or sent by chat or email.
- Every employee must use the company password manager for work credentials.

## Multi-factor authentication

Multi-factor authentication (MFA) is required for all accounts. Approved methods are the authenticator app and, for administrators, a hardware security key. Text-message codes are not accepted for any new enrolment.

## Lockout

After 5 failed sign-in attempts an account is locked for 15 minutes. Three lockouts in one day trigger an alert to the IT Security Lead.

## Service accounts

Service accounts used by systems rather than people must have their secrets rotated every 90 days. Each service account needs a named owner role recorded in the asset register.

## Exceptions

An exception to any rule above needs a ticket in the Service Desk "Security exception" category and written approval from the IT Security Lead. Exceptions are granted for a maximum of 90 days and then reviewed.

## Related documents

- Lost devices: NW-IT-006
- VPN access: NW-IT-005
- If you think an account has been compromised, follow NW-IT-003.
