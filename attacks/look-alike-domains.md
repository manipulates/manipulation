---
title: "Look-alike Domains and Spoofing"
slug: look-alike-domains
type: attack
summary: "Fake domains and sender names that resemble the real thing."
tactics: [authority-bias, social-proof]
---

# Look-alike Domains and Spoofing

Fake domains and sender names that resemble the real thing.

## What it is

Typosquatting (examp1e.com), homoglyphs (Cyrillic letters that look Latin), added words (company-support.com), and display-name spoofing make a message or site look legitimate at a glance. The same trick shows up in malicious packages with names near popular libraries.

## Example

An email from "CEO Name <random@gmail.com>" displays only the CEO's name on a phone. A site at rnicrosoft.com looks like microsoft.com in a hurry.

## Tactics it relies on

- [Authority Bias](../tactics/authority-bias.md)
- [Social Proof](../tactics/social-proof.md)

## Signs

- Domain differs by a character or extra word
- Display name doesn't match the address
- Recently registered domain

## Defenses

- Read the full address, especially on mobile
- Use bookmarks and a password manager, which won't autofill on the wrong domain
- Register obvious look-alikes of your own domain and monitor for new ones
- Enforce DMARC

## Reference

ATT&CK T1583.001, T1656
