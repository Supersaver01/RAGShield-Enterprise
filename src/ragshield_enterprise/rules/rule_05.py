from ragshield_enterprise.rules.base import BaseRule


class Rule05(BaseRule):
    rule_id = "RAGSHIELD_ENTERPRISE-005"
    title = 'Review Tenant isolation control'
    severity = 'critical'
    field = 'tenant_isolation'
    operator = 'falsey'
    expected = 'Tenant isolation is not enforced'
    description = 'Detects risky value for tenant_isolation'
    remediation = 'Partition indexes and enforce tenant authorization at retrieval time.'
