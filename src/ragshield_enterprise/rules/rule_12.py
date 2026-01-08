from ragshield_enterprise.rules.base import BaseRule


class Rule12(BaseRule):
    rule_id = "RAGSHIELD_ENTERPRISE-012"
    title = 'Review Data retention days control'
    severity = 'medium'
    field = 'data_retention_days'
    operator = 'gt'
    expected = 30
    description = 'Detects risky value for data_retention_days'
    remediation = 'Set retention limits and implement deletion propagation across indexes.'
