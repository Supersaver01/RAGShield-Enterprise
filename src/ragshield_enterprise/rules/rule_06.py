from ragshield_enterprise.rules.base import BaseRule


class Rule06(BaseRule):
    rule_id = "RAGSHIELD_ENTERPRISE-006"
    title = 'Review Retrieval top k control'
    severity = 'low'
    field = 'retrieval_top_k'
    operator = 'gt'
    expected = 20
    description = 'Detects risky value for retrieval_top_k'
    remediation = 'Use a bounded retrieval window and validate relevance before generation.'
