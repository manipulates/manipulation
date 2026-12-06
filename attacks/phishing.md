---
title: "Phishing"
slug: phishing
type: attack
summary: "Mass messages that imitate a trusted sender to steal credentials or deliver malware."
tactics: [false-urgency, fear-manipulation, scarcity, authority-bias]
---

# Phishing

Mass messages that imitate a trusted sender to steal credentials or deliver malware.

## What it is

Phishing casts a wide net, sending the same lure to many people. The message impersonates a bank, a delivery service, a SaaS vendor, or an internal team, and pushes the reader to click a link, open an attachment, or enter credentials on a fake page. Even a low click rate pays off at volume.

## Example

A fake "your Microsoft 365 password expires today" email links to a convincing login page that forwards the entered credentials to the attacker.

## Tactics it relies on

- [False Urgency](../tactics/false-urgency.md)
- [Fear Manipulation](../tactics/fear-manipulation.md)
- [Scarcity](../tactics/scarcity.md)
- [Authority Bias](../tactics/authority-bias.md)

## Signs

- Unexpected message with urgency or a threat
- Sender domain or display name that doesn't match
- Link text that differs from the real destination
- Generic greeting, odd grammar, or mismatched branding

## Defenses

- Don't click. Go to the site yourself or use a saved bookmark
- Report suspicious messages with a one-click report button
- Use phishing-resistant MFA (FIDO2 or passkeys) so stolen passwords are not enough
- Filter and authenticate mail (SPF, DKIM, DMARC)

## Reference

ATT&CK T1566
