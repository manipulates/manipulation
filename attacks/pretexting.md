---
title: "Pretexting"
slug: pretexting
type: attack
summary: "Inventing a believable scenario and identity to get information or access."
tactics: [mirroring, authority-bias, foot-in-the-door, selective-memory, playing-the-victim]
---

# Pretexting

Inventing a believable scenario and identity to get information or access.

## What it is

A pretext is a story with a role in it, such as a new hire, auditor, vendor, IT worker, or customer in trouble. The attacker builds the story from recon, then uses it to justify why the target should help. The best pretexts are boring and plausible, and often involve nothing more than an ordinary request made confidently.

## Example

In the 2006 Hewlett-Packard board investigation, investigators posed as board members and journalists to obtain phone records from carriers. Kevin Mitnick's accounts of calling company staff while posing as colleagues are the classic reference.

## Tactics it relies on

- [Mirroring](../tactics/mirroring.md)
- [Authority Bias](../tactics/authority-bias.md)
- [Foot-in-the-Door](../tactics/foot-in-the-door.md)
- [Selective Memory](../tactics/selective-memory.md)
- [Playing the Victim](../tactics/playing-the-victim.md)

## Signs

- The caller knows some details and asks for the rest
- A request that bypasses the normal process "just this once"
- Rapport followed by a favor
- Pressure when you ask to verify

## Defenses

- Verify identity through a channel you already trust, never details supplied by the caller
- Write the verification procedure so it applies to everyone, including executives
- Train staff on what information should never be given by phone or email
- Make "let me call you back" an accepted answer

## Reference

ATT&CK T1598, T1656

## Sources

- [US House hearing on the HP pretexting case](https://www.govinfo.gov/content/pkg/CHRG-109hhrg31472/html/CHRG-109hhrg31472.htm)
