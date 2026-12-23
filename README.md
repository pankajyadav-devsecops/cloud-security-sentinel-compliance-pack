# Cloud Security, Sentinel & Compliance Pack

[![Microsoft Sentinel](https://img.shields.io/badge/SIEM%20%26%20SOAR-Microsoft%20Sentinel-0078D4?style=for-the-badge&logo=microsoftazure&logoColor=white)](#secops--compliance-architecture)
[![CIS Compliance](https://img.shields.io/badge/Compliance-CIS%20%7C%20ISO%2027001%20%7C%20NIST-10B981?style=for-the-badge)](#repository-structure)
[![Azure Policy](https://img.shields.io/badge/Guardrails-Policy--as--Code-8B5CF6?style=for-the-badge)](#repository-structure)
[![Python](https://img.shields.io/badge/Automation-Secret%20Expiry%20Audit-F59E0B?style=for-the-badge&logo=python&logoColor=white)](#quick-start)

Enterprise **Cloud Security, Compliance-as-Code, and SIEM/SOAR Automation Pack** for Azure. Combines preventive **Azure Policy CIS/TLS guardrails**, **Microsoft Sentinel KQL threat-hunting rules**, automated **SOAR incident quarantine playbooks**, and **Key Vault expiry auditing**.

---

## SecOps & Compliance Architecture

```mermaid
flowchart LR
    Policy["Preventive Guardrails<br/>CIS Initiative + TLS 1.2 Policy"] --> Logs["Diagnostic Telemetry<br/>Entra ID + Key Vault + Firewall"]
    Logs --> Sentinel["Microsoft Sentinel SIEM<br/>KQL Analytics Rules"]
    Sentinel -->|"High Severity Incident"| SOAR["SOAR Logic App Playbook<br/>Isolate NIC + Revoke Session"]
    SOAR --> SecOps["SecOps / SOC Notification<br/>Teams + ITSM Ticket"]
```

---

## Repository Structure

```text
cloud-security-sentinel-compliance-pack/
├── azure-policies/
│   ├── cis-compliance-initiative.json         # CIS & Defender baseline PolicySet
│   └── enforce-https-and-tls12.json           # Deny non-HTTPS / TLS < 1.2 endpoints
├── sentinel/
│   └── analytics-rules/
│       ├── entra-impossible-travel-and-bruteforce.kql
│       ├── firewall-c2-egress-detection.kql
│       └── keyvault-mass-secret-access.kql
├── soar-playbooks/
│   └── quarantine-compromised-vm.json         # Logic App SOAR isolation playbook
├── scripts/
│   └── audit_cert_and_secret_expiry.py        # Key Vault secret/cert rotation auditor
├── .gitignore
├── LICENSE
└── README.md
```

---

## Quick Start

### 1. Deploy Compliance Policy Initiative

```bash
az policy set-definition create \
  --name "ent-cis-compliance-baseline" \
  --display-name "Enterprise CIS & TLS Security Baseline" \
  --definitions @azure-policies/cis-compliance-initiative.json
```

### 2. Audit Key Vault Expiry Windows

```bash
python scripts/audit_cert_and_secret_expiry.py \
  --inventory sample-expiry-inventory.json \
  --warn-days 30
```
