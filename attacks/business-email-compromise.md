---
title: "Business Email Compromise"
slug: business-email-compromise
type: attack
summary: "Impersonating or hijacking a business email account to redirect payments or data."
tactics: [authority-bias, false-urgency, triangulation, silent-treatment]
---

# Business Email Compromise

Impersonating or hijacking a business email account to redirect payments or data.

## What it is

BEC covers CEO fraud, vendor impersonation, and invoice fraud. The attacker either spoofs a trusted address or takes over a real mailbox, then sends payment instructions or changes bank details. FBI IC3 reports consistently rank BEC among the most financially damaging cybercrime categories, with losses in the billions of dollars each year.

## Example

A real vendor's mailbox is compromised. The attacker replies to an actual invoice thread with new bank details, and finance pays the wrong account.

## Tactics it relies on

- [Authority Bias](../tactics/authority-bias.md)
- [False Urgency](../tactics/false-urgency.md)
- [Triangulation](../tactics/triangulation.md)
- [Silent Treatment](../tactics/silent-treatment.md)

## Signs

- Change in payment details or a new account
- Executive urgency combined with unavailability ("I'm in a meeting")
- Slightly altered sender domain
- Requests to keep the matter confidential

## Defenses

- Verify any change to bank details by calling a known number
- Require dual approval for wire transfers
- Alert on mailbox rules and forwarding
- Report immediately, because a fast call to the bank can sometimes recall funds

## Reference

ATT&CK T1566, T1656

## Sources

- [FBI IC3 2025 Internet Crime Report](https://www.ic3.gov/AnnualReport/Reports/2025_IC3Report.pdf)
