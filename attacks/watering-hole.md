---
title: "Watering Hole"
slug: watering-hole
type: attack
summary: "Compromising a website the target already trusts and visits."
tactics: [social-proof, authority-bias]
---

# Watering Hole

Compromising a website the target already trusts and visits.

## What it is

Instead of reaching the target, the attacker infects a site they use, such as an industry forum, a vendor portal, or a local news site. The social engineering is trust in a familiar place, and there may be no suspicious message at all.

## Example

A trade association site that members check daily is modified to deliver malware to visitors from specific companies.

## Tactics it relies on

- [Social Proof](../tactics/social-proof.md)
- [Authority Bias](../tactics/authority-bias.md)

## Signs

- Unexpected prompts or downloads on a normally trusted site
- Browser or update warnings from familiar pages

## Defenses

- Keep browsers and plugins updated
- Use network and endpoint monitoring
- Isolate browsing for high-risk roles
- Treat unexpected download prompts as suspect even on trusted sites

## Reference

ATT&CK T1189
