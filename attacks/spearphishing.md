---
title: "Spearphishing"
slug: spearphishing
type: attack
summary: "Phishing tailored to one person or a small group, using researched detail."
tactics: [flattery, mirroring, authority-bias, false-urgency]
---

# Spearphishing

Phishing tailored to one person or a small group, using researched detail.

## What it is

Where phishing is a net, spearphishing is a harpoon. The attacker uses recon to personalize the message with the target's name, role, projects, colleagues, or interests, which makes it far more convincing and much harder for filters to catch.

## Example

In 2011 attackers sent emails titled "2011 Recruitment Plan" to two small groups of RSA employees. The attached spreadsheet exploited a zero-day flaw, and the intruders went on to take information related to RSA's SecurID product.

## Tactics it relies on

- [Flattery](../tactics/flattery.md)
- [Mirroring](../tactics/mirroring.md)
- [Authority Bias](../tactics/authority-bias.md)
- [False Urgency](../tactics/false-urgency.md)

## Signs

- Message references real projects or people
- Sender is plausible but unverified
- The ask fits your role a little too well
- Out-of-pattern file types or links

## Defenses

- Verify unexpected attachments with the sender through another channel
- Sandbox and scan attachments
- Limit macros and risky file types
- Protect high-value targets (finance, IT admins, executives) with stricter controls

## Reference

ATT&CK T1566.001, T1566.002

## Sources

- [Dark Reading on the RSA attack](https://www.darkreading.com/attacks-breaches/rsa-secureid-attack-began-with-excel-file-rigged-with-flash-zero-day)
