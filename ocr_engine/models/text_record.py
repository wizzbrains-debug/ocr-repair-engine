from dataclasses import dataclass, field
from typing import Dict, List, Any


@dataclass
class TextRecord:
    original_text: str
    cleaned_text: str = ""
    confidence: float = 1.0
    metadata: Dict[str, Any] = field(default_factory=dict)

    def __post_init__(self):
        if not self.cleaned_text:
            self.cleaned_text = self.original_text

        # Initialize metadata structure safely
        self.metadata.setdefault("applied_rules", [])
        self.metadata.setdefault("stage_scores", {})
        self.metadata.setdefault("warnings", [])

    def add_rule_application(
        self,
        stage: str,
        rule_id: str,
        before: str,
        after: str,
        confidence: float
    ):
        self.metadata["applied_rules"].append({
            "stage": stage,
            "rule_id": rule_id,
            "before": before,
            "after": after,
            "confidence": confidence
        })

    def add_warning(self, message: str):
        self.metadata["warnings"].append(message)

    def set_stage_confidence(self, stage: str, score: float):
        self.metadata["stage_scores"][stage] = score
