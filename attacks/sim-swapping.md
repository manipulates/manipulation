---
title: "SIM Swapping"
slug: sim-swapping
type: attack
summary: "Convincing a mobile carrier to move a victim's phone number to the attacker's SIM."
tactics: [authority-bias, playing-the-victim, false-urgency]
---

# SIM Swapping

Convincing a mobile carrier to move a victim's phone number to the attacker's SIM.

## What it is

Attackers use recon and impersonation, or sometimes a bribed insider, to get the carrier to port the number. Then SMS-based codes and account recovery flow to the attacker, who can reset passwords on email, banking, and crypto accounts.

## Example

A victim's phone suddenly loses service. Minutes later, their email and exchange accounts are reset.

## Tactics it relies on

- [Authority Bias](../tactics/authority-bias.md)
- [Playing the Victim](../tactics/playing-the-victim.md)
- [False Urgency](../tactics/false-urgency.md)

## Signs

- Sudden loss of cell service
- Unexpected account recovery emails
- Texts about SIM changes

## Defenses

- Add a carrier account PIN and port-out lock
- Prefer authenticator apps or hardware keys over SMS
- Keep personal details such as your phone number off public profiles

## Reference

ATT&CK T1451 (mobile)
