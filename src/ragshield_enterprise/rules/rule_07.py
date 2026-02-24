from ragshield_enterprise.rules.base import BaseRule


class Rule07(BaseRule):
    rule_id = "RAGSHIELD_ENTERPRISE-007"
    title = 'Review Output filter control'
    severity = 'high'
    field = 'output_filter'
    operator = 'falsey'
    expected = 'Generated output safety filtering is disabled'
    description = 'Detects risky value for output_filter'
    remediation = 'Apply policy checks and sensitive-data filters before returning output.'
