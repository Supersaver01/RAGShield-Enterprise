from ragshield_enterprise.rules.base import BaseRule


class Rule10(BaseRule):
    rule_id = "RAGSHIELD_ENTERPRISE-010"
    title = 'Review Vector store public control'
    severity = 'critical'
    field = 'vector_store_public'
    operator = 'truthy'
    expected = 'Vector store endpoint is publicly exposed'
    description = 'Detects risky value for vector_store_public'
    remediation = 'Restrict network access and require authenticated service identities.'
