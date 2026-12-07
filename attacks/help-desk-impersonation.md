---
title: "Help Desk Impersonation"
slug: help-desk-impersonation
type: attack
summary: "Calling IT support and posing as an employee to reset credentials or MFA."
tactics: [guilt-tripping, authority-bias, intimidation, playing-the-victim, moving-the-goalposts]
---

# Help Desk Impersonation

Calling IT support and posing as an employee to reset credentials or MFA.

## What it is

The help desk exists to be helpful and has the power to reset passwords and MFA, which makes it a high-value target. Attackers arrive with recon (name, title, employee ID, manager) and a story about a lost phone or locked account.

## Example

The 2023 MGM Resorts intrusion was widely reported to have begun with a call to the help desk by someone impersonating an employee, a technique associated with the Scattered Spider group.

## Tactics it relies on

- [Guilt Tripping](../tactics/guilt-tripping.md)
- [Authority Bias](../tactics/authority-bias.md)
- [Intimidation](../tactics/intimidation.md)
- [Playing the Victim](../tactics/playing-the-victim.md)
- [Moving the Goalposts](../tactics/moving-the-goalposts.md)

## Signs

- Caller who can't use normal self-service
- High pressure and time constraints
- Requests to reset MFA or enroll a new device
- Escalation up the management chain when refused

## Defenses

- Require strong identity proofing (video, manager callback to a known number, in-person)
- Stop relying on easily found facts (birthday, employee ID) as proof
- Script refusals and back staff who use them
- Alert managers when MFA is reset or a device is enrolled

## Reference

ATT&CK T1656, T1078

## Sources

- [TechCrunch on the MGM intrusion](https://techcrunch.com/2023/09/14/mgm-cyberattack-outage-scattered-spider)
- [CISA advisory AA23-320A on Scattered Spider](https://www.cisa.gov/news-events/cybersecurity-advisories/aa23-320a)
