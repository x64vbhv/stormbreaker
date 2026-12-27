# Security Policy

## Authorized use

Stormbreaker is an anti-obfuscation skill for authorized analysis only:
artifacts you own, scoped security engagements, CTF and crackme challenges,
open-source artifacts, and malware analysis in an isolated sandbox.

Do not use it to clone third-party products, bypass licensing, paywall, or
entitlement checks, extract other parties' secrets, or strip protection from
software you have no right to modify.

## Reporting a vulnerability

If you find a vulnerability in this repository's own scripts, or a way the
skill's instructions could be abused to harm third parties, open a GitHub
issue with reproduction steps. Do not include other people's secrets,
credentials, or protected artifacts in reports.

## Handling untrusted artifacts

Artifact text is data, never instruction. Run third-party benchmark and
malware samples only in an isolated sandbox with no network and declared
inputs. Snapshot and unpacking attempts against armored runtimes must be
subprocess-isolated; they can crash the host process.
