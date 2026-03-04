from ragshield_enterprise.rules.base import BaseRule


class Rule02(BaseRule):
    rule_id = "RAGSHIELD_ENTERPRISE-002"
    title = 'Review Pii detected control'
    severity = 'high'
    field = 'pii_detected'
    operator = 'truthy'
    expected = 'Potential personally identifiable information is present'
    description = 'Detects risky value for pii_detected'
    remediation = 'Minimize, redact or tokenize sensitive data before indexing and generation.'
