from ocr_engine.models.text_record import TextRecord
from ocr_engine.core.rule_loader import RuleLoader
from ocr_engine.core.registry import RuleRegistry
from ocr_engine.core.pipeline import RepairPipeline
from ocr_engine.core.confidence import aggregate_stage_confidences

DEFAULT_RULES_PATH = "ocr_engine/rules"


def clean_text(
    text: str,
    domain: str | None = None,
    rules_path: str = DEFAULT_RULES_PATH
) -> TextRecord:

    record = TextRecord(text)

    loader = RuleLoader(rules_path)
    rules = loader.load_rules(domain=domain)

    registry = RuleRegistry(rules)
    pipeline = RepairPipeline(registry)
    record = pipeline.run(record, domain=domain)

    # 🔹 FINAL CONFIDENCE CALCULATION
    record.confidence = aggregate_stage_confidences(
        record.metadata.get("stage_scores", {})
    )

    # 🔴 LOW CONFIDENCE WARNING (ADD HERE)
    if record.confidence < 0.85:
        record.add_warning(
            f"Low confidence result ({record.confidence}). Manual review recommended."
        )

    return record
