from ragshield_enterprise.rules.base import BaseRule


class Rule03(BaseRule):
    rule_id = "RAGSHIELD_ENTERPRISE-003"
    title = 'Review Prompt injection detected control'
    severity = 'high'
    field = 'prompt_injection_detected'
    operator = 'truthy'
    expected = 'Prompt-injection indicator was detected in retrieved content'
    description = 'Detects risky value for prompt_injection_detected'
    remediation = 'Treat retrieved text as untrusted data and isolate it from system instructions.'
