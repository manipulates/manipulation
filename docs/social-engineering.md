# Social engineering

Social engineering is manipulating people into taking an action or revealing information that benefits an attacker. It targets trust, habit, and helpfulness and goes around technical controls. The levers are the same ones this guide covers in personal relationships: authority, urgency, fear, flattery, and the wish to be helpful.

## How an attack usually unfolds

1. **Recon.** The attacker collects what's public: org charts, LinkedIn, conference talks, social posts, leaked data, vendor names. This is OSINT, and it is what makes later steps convincing.
2. **Pretext.** They pick a story and an identity: new hire, IT, vendor, auditor, executive, recruiter, someone in distress.
3. **Contact and rapport.** Email, text, phone, social media, or in person. [Mirroring](../tactics/mirroring.md) and [flattery](../tactics/flattery.md) lower the target's guard.
4. **Pressure and ask.** [Urgency](../tactics/false-urgency.md), [authority](../tactics/authority-bias.md), [fear](../tactics/fear-manipulation.md), or [guilt](../tactics/guilt-tripping.md) push the target past the point of checking.
5. **Exploitation and exit.** Credentials, money, access, or data change hands, and the attacker disappears. Sometimes they keep the access and come back.

Many real attacks escalate in small steps, as in [foot-in-the-door](../tactics/foot-in-the-door.md) and [boundary testing](../tactics/boundary-testing.md).

## Common attack types

Each links to a full page in [attacks/](../attacks/).

| Type | Channel | Typical tactics |
|---|---|---|
| [Phishing](../attacks/phishing.md) | Email | False urgency, fear, authority, scarcity |
| [Spearphishing](../attacks/spearphishing.md) | Email, social media | Flattery, mirroring, authority |
| [Smishing](../attacks/smishing.md) | SMS | False urgency, fear |
| [Vishing](../attacks/vishing.md) | Phone | Authority, intimidation, guilt tripping, playing the victim |
| [Business email compromise](../attacks/business-email-compromise.md) | Email | Authority, false urgency, triangulation |
| [Pretexting](../attacks/pretexting.md) | Any | Mirroring, foot-in-the-door, selective memory |
| [Romance and investment fraud](../attacks/romance-and-pig-butchering.md) | Social, dating, messaging | Love bombing, future faking, intermittent reinforcement |
| [Sextortion](../attacks/sextortion.md) | Social, messaging | Emotional blackmail, fear manipulation |
| [Baiting](../attacks/baiting.md) | Physical media, downloads | Scarcity, curiosity |
| [Tailgating](../attacks/tailgating.md) | Physical | Authority, social proof, boundary testing |
| [Reverse social engineering](../attacks/reverse-social-engineering.md) | Pop-ups, search ads | Playing hard to get |
| [MFA fatigue](../attacks/mfa-fatigue.md) | Push notifications | False urgency, repetition |

## Cialdini's principles

Robert Cialdini's research on influence is a common frame for these techniques. Attackers use the same principles that sales and fundraising use, and the difference is deception and intent.

| Principle | In this guide |
|---|---|
| Reciprocity | [Door-in-the-face](../tactics/door-in-the-face.md), [love bombing](../tactics/love-bombing.md) |
| Commitment and consistency | [Foot-in-the-door](../tactics/foot-in-the-door.md), [moving the goalposts](../tactics/moving-the-goalposts.md) |
| Social proof | [Social proof](../tactics/social-proof.md), [comparison](../tactics/comparison.md) |
| Authority | [Authority bias](../tactics/authority-bias.md), [intimidation](../tactics/intimidation.md) |
| Liking | [Flattery](../tactics/flattery.md), [mirroring](../tactics/mirroring.md) |
| Scarcity | [Scarcity](../tactics/scarcity.md), [false urgency](../tactics/false-urgency.md), [playing hard to get](../tactics/playing-hard-to-get.md) |

## What actually helps

- **Verify out of band.** Confirm any unusual request through a channel you already trust (a known phone number, an internal directory), never the contact details in the message.
- **Normalize slowing down.** Make pausing allowed, expected, and never penalized. Time pressure is the attacker's friend.
- **Make verification impersonal.** A procedure applied to everyone removes the social cost of refusing. See [guilt tripping](../tactics/guilt-tripping.md) and [intimidation](../tactics/intimidation.md).
- **Dual control for money and access.** No single person can change bank details, wire funds, or reset MFA on a phone call alone.
- **Phishing-resistant MFA.** FIDO2 security keys and passkeys can't be talked out of a victim the way a six-digit code or a push approval can.
- **Blame-free reporting.** People who click and then report fast are an asset. People who hide it because of shame are a liability. Skip public shaming in phishing simulations.
- **Logs over memory.** Approvals and instructions belong in tickets and records. See [gaslighting](../tactics/gaslighting.md) and [selective memory](../tactics/selective-memory.md).
- **Tell people what you will never ask.** For example: we will never ask for your MFA code, and finance will never change bank details by email alone.

## MITRE ATT&CK references

- [T1566 Phishing](https://attack.mitre.org/techniques/T1566/)
- [T1598 Phishing for Information](https://attack.mitre.org/techniques/T1598/)
- [T1656 Impersonation](https://attack.mitre.org/techniques/T1656/)
- [T1621 Multi-Factor Authentication Request Generation](https://attack.mitre.org/techniques/T1621/)

## Further reading

- Robert Cialdini, *Influence: The Psychology of Persuasion*
- Christopher Hadnagy, *Social Engineering: The Science of Human Hacking*
- Kevin Mitnick, *The Art of Deception*
- Susan Forward, *Emotional Blackmail*
- Verizon, *Data Breach Investigations Report* (annual)
- FBI IC3, *Internet Crime Report* (annual)
