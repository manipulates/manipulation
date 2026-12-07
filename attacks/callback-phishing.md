---
title: "Callback Phishing"
slug: callback-phishing
type: attack
summary: "An email with no link or attachment, only a phone number to call."
tactics: [fear-manipulation, false-urgency, authority-bias, reverse-social-engineering]
---

# Callback Phishing

An email with no link or attachment, only a phone number to call.

## What it is

Because the message contains nothing malicious on its face, it slips past mail filters. It claims a charge, subscription, or invoice and tells the recipient to call to dispute it. On the call, the attacker walks the victim into installing remote access software or paying.

## Example

A fake "your subscription has renewed for $499" invoice. The victim calls the number, and the "agent" asks them to install a remote support tool to cancel it. This pattern is often called TOAD (telephone-oriented attack delivery) and has been tied to BazarCall campaigns.

## Tactics it relies on

- [Fear Manipulation](../tactics/fear-manipulation.md)
- [False Urgency](../tactics/false-urgency.md)
- [Authority Bias](../tactics/authority-bias.md)
- [Reverse Social Engineering](reverse-social-engineering.md)

## Signs

- Unexpected invoice for something you didn't buy
- Only a phone number, no account details
- Request to install remote access software

## Defenses

- Check charges in your bank or vendor account directly
- Never install remote access tools at a caller's request
- Report the message and block the sender

## Reference

ATT&CK T1566

## Sources

- [HHS analyst note on BazarCall](https://www.hhs.gov/sites/default/files/baza-r-call-campaigns-analyst-note.pdf)
