from typing import Dict
import math


def aggregate_stage_confidences(stage_scores: Dict[str, float]) -> float:
    """
    Aggregate stage confidences using geometric mean.

    Args:
        stage_scores: dict like {'word': 0.95, 'character': 0.9}

    Returns:
        final confidence float
    """

    if not stage_scores:
        return 1.0

    product = 1.0
    count = 0

    for score in stage_scores.values():
        if not isinstance(score, (int, float)):
            continue
        if score <= 0:
            continue

        product *= score
        count += 1

    if count == 0:
        return 1.0

    return round(product ** (1 / count), 3)
