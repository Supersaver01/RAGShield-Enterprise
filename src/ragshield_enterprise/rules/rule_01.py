from ragshield_enterprise.rules.base import BaseRule


class Rule01(BaseRule):
    rule_id = "RAGSHIELD_ENTERPRISE-001"
    title = 'Review Document acl enforced control'
    severity = 'critical'
    field = 'document_acl_enforced'
    operator = 'falsey'
    expected = 'Document-level access controls are not enforced during retrieval'
    description = 'Detects risky value for document_acl_enforced'
    remediation = 'Filter retrieval results by the requesting user and document ACL.'
