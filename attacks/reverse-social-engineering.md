---
title: "Reverse Social Engineering"
slug: reverse-social-engineering
type: attack
summary: "Making the victim contact the attacker, so they trust the conversation."
tactics: [playing-hard-to-get, fear-manipulation, authority-bias]
---

# Reverse Social Engineering

Making the victim contact the attacker, so they trust the conversation.

## What it is

The attacker creates or exploits a problem, then positions themselves as the solution. The victim calls them, so the victim sets the trust. It may start with sabotage, a pop-up warning, a search ad, or an email with a support number.

## Example

A browser page claims your computer is infected and shows a support number. You call, and the agent asks you to install remote support software.

## Tactics it relies on

- [Playing Hard to Get](../tactics/playing-hard-to-get.md)
- [Fear Manipulation](../tactics/fear-manipulation.md)
- [Authority Bias](../tactics/authority-bias.md)

## Signs

- A warning that demands you call a number
- Support number from a pop-up or an ad
- Remote access requested early

## Defenses

- Close the page. Real warnings never come with a phone number
- Use contact details from the vendor's official site
- Don't install remote tools for callers

## Reference

ATT&CK T1566

## Sources

- [FTC on tech support scams](https://consumer.ftc.gov/articles/how-spot-avoid-and-report-tech-support-scams)
