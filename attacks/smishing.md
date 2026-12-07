---
title: "Smishing"
slug: smishing
type: attack
summary: "Phishing delivered by SMS or messaging apps."
tactics: [false-urgency, fear-manipulation, authority-bias]
---

# Smishing

Phishing delivered by SMS or messaging apps.

## What it is

Text messages feel personal and urgent, and people tend to trust them more than email. Lures include package delivery problems, bank fraud alerts, toll notices, and fake HR messages. On mobile, it's harder to inspect a link.

## Example

In 2022, attackers sent Twilio employees text messages that looked like IT notices, leading to a credential-harvesting site and then a breach.

## Tactics it relies on

- [False Urgency](../tactics/false-urgency.md)
- [Fear Manipulation](../tactics/fear-manipulation.md)
- [Authority Bias](../tactics/authority-bias.md)

## Signs

- Unexpected text with a link and a deadline
- Sender number or shortcode you don't recognize
- Instruction to reply with a code

## Defenses

- Don't tap links in unexpected texts. Open the app or site directly
- Never share one-time codes
- Report and block the sender
- Use hardware keys or passkeys for work accounts

## Reference

ATT&CK T1660 (Mobile, Phishing)

## Sources

- [Twilio's incident report](https://www.twilio.com/blog/august-2022-social-engineering-attack)
