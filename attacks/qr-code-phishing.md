---
title: "QR Code Phishing"
slug: qr-code-phishing
type: attack
summary: "Malicious QR codes that send people to fake login or payment pages."
tactics: [false-urgency, authority-bias]
---

# QR Code Phishing

Malicious QR codes that send people to fake login or payment pages.

## What it is

Often called quishing. A QR code hides the destination URL, bypasses link scanners that don't read images, and moves the victim to their personal phone, often outside corporate protections. It appears in emails, posters, parking meters, and fake packages.

## Example

A "scan to review your document" email with a QR code that leads to a credential harvesting page.

## Tactics it relies on

- [False Urgency](../tactics/false-urgency.md)
- [Authority Bias](../tactics/authority-bias.md)

## Signs

- QR code in an unexpected email
- A sticker placed over a legitimate code
- The landing page asks for credentials right away

## Defenses

- Preview the URL before opening it
- Don't scan codes from unsolicited messages
- Check physical codes for tampering
- Treat the landing page like any other login prompt and navigate to the site yourself

## Reference

ATT&CK T1566
