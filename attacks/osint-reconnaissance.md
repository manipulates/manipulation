---
title: "OSINT Reconnaissance"
slug: osint-reconnaissance
type: attack
summary: "Collecting public information about a target before any contact is made."
tactics: [mirroring, flattery, authority-bias]
---

# OSINT Reconnaissance

Collecting public information about a target before any contact is made.

## What it is

Almost every targeted attack starts here. Attackers read LinkedIn, company sites, job postings, conference talks, social media, press releases, code repositories, and breach dumps to learn names, roles, reporting lines, vendors, software in use, and personal details. None of it needs hacking, and none of it is visible to the target.

## Example

A job posting lists the exact EDR product and VPN a company uses. A staff page gives names and titles for the finance team. A holiday post shows an executive is traveling. Together they make a convincing pretext.

## Tactics it relies on

- [Mirroring](../tactics/mirroring.md)
- [Flattery](../tactics/flattery.md)
- [Authority Bias](../tactics/authority-bias.md)

## Signs

- Rarely detectable directly
- Later contact that knows more than it should
- Pretexts that use correct internal names and jargon

## Defenses

- Limit what you publish, such as org charts, tech stack in job ads, and out-of-office detail
- Assume your public profile is known and treat shared context as zero proof of identity
- Run an OSINT exercise on your own organization to see what an attacker sees
- Brief executives and finance staff, who get profiled most

## Reference

ATT&CK T1589, T1591, T1593
