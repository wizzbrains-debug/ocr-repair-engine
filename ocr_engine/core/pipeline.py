from ocr_engine.modules.repair.character_executor import CharacterRuleExecutor
from ocr_engine.modules.repair.word_executor import WordRuleExecutor
from ocr_engine.models.text_record import TextRecord


class RepairPipeline:
    def __init__(self, registry):
        self.registry = registry

    def run(self, record: TextRecord, domain: str | None = None) -> TextRecord:
        # ---- CHARACTER STAGE ----
        char_rules = self.registry.get_rules(stage="repair", domain=domain)
        char_rules = [r for r in char_rules if r.get("type") == "character"]

        if char_rules:
            record = CharacterRuleExecutor(char_rules).process(record)

        # ---- WORD STAGE ----
        word_rules = self.registry.get_rules(stage="repair", domain=domain)
        word_rules = [r for r in word_rules if r.get("type") == "word"]

        if word_rules:
            record = WordRuleExecutor(word_rules).process(record)

        return record
