import json
from pathlib import Path
from typing import List, Dict, Any


REQUIRED_FIELDS = {"id", "type", "confidence", "enabled"}
ALLOWED_TYPES = {"character", "word", "sentence"}


class RuleLoaderError(Exception):
    pass


class RuleLoader:
    def __init__(self, rules_path: str):
        self.rules_path = Path(rules_path)

    def load_rules(self, domain: str | None = None) -> List[Dict[str, Any]]:
        if not self.rules_path.exists():
            raise RuleLoaderError(f"Rules path not found: {self.rules_path}")

        all_rules: List[Dict[str, Any]] = []

        for file in self.rules_path.glob("*.json"):
            rules = self._load_file(file)
            all_rules.extend(rules)

        return self._filter_rules(all_rules, domain)

    def _load_file(self, file_path: Path) -> List[Dict[str, Any]]:
        try:
            with open(file_path, "r", encoding="utf-8") as f:
                data = json.load(f)
        except Exception as e:
            raise RuleLoaderError(f"Invalid JSON in {file_path}: {e}")

        if not isinstance(data, list):
            raise RuleLoaderError(f"Rules file must contain a list: {file_path}")

        validated_rules = []
        for rule in data:
            self._validate_rule(rule, file_path)
            validated_rules.append(rule)

        return validated_rules

    def _validate_rule(self, rule: Dict[str, Any], file_path: Path):
        missing = REQUIRED_FIELDS - rule.keys()
        if missing:
            raise RuleLoaderError(
                f"Rule missing fields {missing} in {file_path}"
            )

        if rule["type"] not in ALLOWED_TYPES:
            raise RuleLoaderError(
                f"Invalid rule type '{rule['type']}' in {file_path}"
            )

        confidence = rule["confidence"]
        if not isinstance(confidence, (int, float)) or not (0 <= confidence <= 1):
            raise RuleLoaderError(
                f"Invalid confidence {confidence} in {file_path}"
            )

    def _filter_rules(
        self, rules: List[Dict[str, Any]], domain: str | None
    ) -> List[Dict[str, Any]]:
        filtered = []

        for rule in rules:
            if not rule.get("enabled", True):
                continue

            rule_domain = rule.get("domain")
            if domain and rule_domain and rule_domain != domain:
                continue

            filtered.append(rule)

        return filtered
