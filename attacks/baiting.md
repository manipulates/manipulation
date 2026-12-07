---
title: "Baiting"
slug: baiting
type: attack
summary: "Leaving or sending something tempting that carries a payload."
tactics: [scarcity, flattery]
---

# Baiting

Leaving or sending something tempting that carries a payload.

## What it is

The bait can be a USB drive labeled "Payroll", a free download, a gift card, or a package. Curiosity or greed does the rest. Modern variants include trojaned software, pirated media, and fake browser updates.

## Example

The FBI warned in January 2022 that FIN7 had been mailing malicious USB drives to businesses in packages posing as Amazon gifts or as COVID-19 guidance from the US Department of Health and Human Services. An earlier FIN7 campaign, in 2020, posed as Best Buy gift cards.

## Tactics it relies on

- [Scarcity](../tactics/scarcity.md)
- [Flattery](../tactics/flattery.md)

## Signs

- Unsolicited media or devices
- Too-good-to-be-true downloads
- Unexpected parcels with USB drives or QR codes

## Defenses

- Never plug in unknown devices
- Disable autorun and restrict removable media
- Hand found devices to security instead of testing them
- Source software from official channels only

## Reference

ATT&CK T1091, T1204

## Sources

- [BleepingComputer on the FBI's FIN7 USB warning](https://www.bleepingcomputer.com/news/security/fbi-hackers-target-us-defense-firms-with-malicious-usb-packages/)
