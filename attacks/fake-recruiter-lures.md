---
title: "Fake Recruiter and Job Lures"
slug: fake-recruiter-lures
type: attack
summary: "Bogus job offers used to deliver malware or harvest data."
tactics: [flattery, breadcrumbing, future-faking, authority-bias]
---

# Fake Recruiter and Job Lures

Bogus job offers used to deliver malware or harvest data.

## What it is

Attackers pose as recruiters from well-known companies, flatter the target's career, and send a job description, coding test, or assessment that carries malware. Candidates also get tricked into handing over ID documents or paying fees.

## Example

Lazarus Group's "Operation Dream Job" targeted people in defense, aerospace, government, and other sectors with fake job offers, malicious documents, and links.

## Tactics it relies on

- [Flattery](../tactics/flattery.md)
- [Breadcrumbing](../tactics/breadcrumbing.md)
- [Future Faking](../tactics/future-faking.md)
- [Authority Bias](../tactics/authority-bias.md)

## Signs

- Unsolicited approach that is vague about the company
- Assessments that must be run on your own machine
- Pressure to move to a private chat app
- Requests for money or documents early

## Defenses

- Verify the recruiter on the company's official site
- Run unknown code only in an isolated VM
- Don't run assessments on a work machine
- Never pay to get a job

## Reference

ATT&CK T1566.003 (via service)

## Sources

- [MITRE ATT&CK C0022, Operation Dream Job](https://attack.mitre.org/campaigns/C0022/)
