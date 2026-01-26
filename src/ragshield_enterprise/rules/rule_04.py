from ragshield_enterprise.rules.base import BaseRule


class Rule04(BaseRule):
    rule_id = "RAGSHIELD_ENTERPRISE-004"
    title = 'Review Citation required control'
    severity = 'medium'
    field = 'citation_required'
    operator = 'falsey'
    expected = 'Generated answers do not require source citations'
    description = 'Detects risky value for citation_required'
    remediation = 'Require traceable citations and abstain when evidence is insufficient.'
