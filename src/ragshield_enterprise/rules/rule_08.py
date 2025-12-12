from ragshield_enterprise.rules.base import BaseRule


class Rule08(BaseRule):
    rule_id = "RAGSHIELD_ENTERPRISE-008"
    title = 'Review Source provenance control'
    severity = 'medium'
    field = 'source_provenance'
    operator = 'falsey'
    expected = 'Document source provenance is not retained'
    description = 'Detects risky value for source_provenance'
    remediation = 'Store source, version, timestamp and ingestion provenance.'
