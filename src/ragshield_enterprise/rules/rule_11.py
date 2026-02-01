from ragshield_enterprise.rules.base import BaseRule


class Rule11(BaseRule):
    rule_id = "RAGSHIELD_ENTERPRISE-011"
    title = 'Review User context required control'
    severity = 'high'
    field = 'user_context_required'
    operator = 'falsey'
    expected = 'Retrieval does not require authenticated user context'
    description = 'Detects risky value for user_context_required'
    remediation = 'Bind every retrieval request to a verified user and tenant context.'
