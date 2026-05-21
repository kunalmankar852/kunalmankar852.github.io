# Incident Response Report

**Incident ID:** INC-20231105-01
**Severity:** HIGH
**Status:** CLOSED
**Date:** 2023-11-05

## 1. Detection
- **Trigger:** Sentinel Alert "Multiple Failed Login Attempts (Brute Force)"
- **Source IP:** 185.x.x.x
- **Target:** HR-WS-01 (Windows Server)

## 2. Investigation
- Analysis of `SecurityEvent` logs showed 50+ failed login attempts for account 'Administrator' within 2 minutes.
- Traffic origin identified as a known malicious IP in threat intelligence feeds.

## 3. Containment & Eradication
- Blocked Source IP at the Azure Network Security Group (NSG) level.
- Disabled the 'Administrator' account temporarily and enforced MFA.

## 4. Recovery
- Verified no successful logins occurred during the window.
- Monitored logs for 24 hours for further activity.

## 5. Lessons Learned
- Recommended implementing Conditional Access policies to restrict logins by geography.
