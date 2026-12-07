---
title: "MFA Fatigue"
slug: mfa-fatigue
type: attack
summary: "Spamming push approval requests until the user taps accept."
tactics: [false-urgency, authority-bias, guilt-tripping]
---

# MFA Fatigue

Spamming push approval requests until the user taps accept.

## What it is

The attacker already has the password and triggers repeated MFA prompts, often late at night. Some also contact the user, posing as IT, to say the prompts are a glitch and to please approve one. It exploits annoyance, habit, and the wish for the prompts to stop.

## Example

In 2022, an Uber contractor's account was reportedly compromised this way, with the attacker also messaging them on WhatsApp posing as IT support.

## Tactics it relies on

- [False Urgency](../tactics/false-urgency.md)
- [Authority Bias](../tactics/authority-bias.md)
- [Guilt Tripping](../tactics/guilt-tripping.md)

## Signs

- MFA prompts you didn't trigger
- A message telling you to approve a prompt
- Prompts at odd hours

## Defenses

- Deny and report any unexpected prompt, and change your password
- Use number matching or phishing-resistant MFA
- Rate-limit prompts and alert on bursts
- Tell staff that IT will never ask them to approve a prompt

## Reference

ATT&CK T1621

## Sources

- [Dark Reading on the Uber breach](https://www.darkreading.com/cyberattacks-data-breaches/uber-breach-external-contractor-mfa-bombing-attack)
