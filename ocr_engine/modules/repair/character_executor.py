import re
from ocr_engine.models.text_record import TextRecord


class CharacterRuleExecutor:
    STAGE = "character"

    def __init__(self, rules: list[dict]):
        self.rules = rules

    def process(self, record: TextRecord) -> TextRecord:
        text = record.cleaned_text
        confidences = []

        for rule in self.rules:
            pattern = rule.get("pattern")
            replacement = rule.get("replacement")
            rule_id = rule.get("id")
            rule_conf = rule.get("confidence", 1.0)

            if not pattern or replacement is None:
                continue

            try:
                new_text, count = re.subn(pattern, replacement, text)
                if count > 0:
                    record.add_rule_application(
                        stage=self.STAGE,
                        rule_id=rule_id,
                        before=text,
                        after=new_text,
                        confidence=rule_conf
                    )
                    text = new_text
                    confidences.append(rule_conf)
            except re.error:
                continue  # never crash engine

        record.cleaned_text = text

        if confidences:
            record.set_stage_confidence(self.STAGE, self._geo_mean(confidences))

        return record

    @staticmethod
    def _geo_mean(values: list[float]) -> float:
        product = 1.0
        for v in values:
            product *= v
        return product ** (1 / len(values))
