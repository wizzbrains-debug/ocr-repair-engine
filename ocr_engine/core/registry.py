from typing import List, Dict, Any


STAGE_ORDER = {
    "character": "repair",
    "word": "repair",
    "sentence": "repair"
}


class RuleRegistry:
    def __init__(self, rules: List[Dict[str, Any]]):
        self.rules = rules

    def get_rules(
        self,
        stage: str,
        domain: str | None = None
    ) -> List[Dict[str, Any]]:
        """
        stage: 'repair' or 'normalization'
        domain: 'food', 'cosmetic', or None
        """
        filtered = []

        for rule in self.rules:
            rule_type = rule.get("type")

            if STAGE_ORDER.get(rule_type) != stage:
                continue

            rule_domain = rule.get("domain")
            if domain and rule_domain and rule_domain != domain:
                continue

            filtered.append(rule)

        # Sort rules by priority (default = 100)
        filtered.sort(key=lambda r: r.get("priority", 100))
        return filtered
