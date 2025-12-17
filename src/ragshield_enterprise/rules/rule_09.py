from ragshield_enterprise.rules.base import BaseRule


class Rule09(BaseRule):
    rule_id = "RAGSHIELD_ENTERPRISE-009"
    title = 'Review Chunk encryption control'
    severity = 'high'
    field = 'chunk_encryption'
    operator = 'falsey'
    expected = 'Stored document chunks are not encrypted'
    description = 'Detects risky value for chunk_encryption'
    remediation = 'Encrypt vector and document stores with managed keys.'
