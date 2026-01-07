import re
from ocr_engine.models.text_record import TextRecord


class WordRuleExecutor:
    STAGE = "word"

    def __init__(self, rules: list[dict]):
        self.rules = rules

    def process(self, record: TextRecord) -> TextRecord:
        text = record.cleaned_text
        tokens = re.findall(r"\w+|\W+", text)
        confidences = []

        for i, token in enumerate(tokens):
            if not token.isalpha():
                continue

            matches = []
            for rule in self.rules:
                if token.lower() == rule.get("pattern", "").lower():
                    matches.append(rule)

            if not matches:
                continue

            # choose highest confidence rule
            best = max(matches, key=lambda r: r.get("confidence", 0))
            new_token = best.get("replacement", token)
            rule_conf = best.get("confidence", 1.0)

            if new_token != token:
                record.add_rule_application(
                    stage=self.STAGE,
                    rule_id=best.get("id"),
                    before=token,
                    after=new_token,
                    confidence=rule_conf
                )
                tokens[i] = new_token
                confidences.append(rule_conf)

        record.cleaned_text = "".join(tokens)

        if confidences:
            record.set_stage_confidence(self.STAGE, self._geo_mean(confidences))

        return record

    @staticmethod
    def _geo_mean(values: list[float]) -> float:
        product = 1.0
        for v in values:
            product *= v
        return product ** (1 / len(values))
