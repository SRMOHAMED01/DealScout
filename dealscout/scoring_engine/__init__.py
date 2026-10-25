"""scoring_engine — DealScout M&A rules-based scoring engine (Palier D)."""

from .rules_scoring import WEIGHTS, assign_recommendation, compute_explanation, compute_scores, normalize_min_max, write_to_gold

__all__ = [
    "WEIGHTS",
    "normalize_min_max",
    "assign_recommendation",
    "compute_explanation",
    "compute_scores",
    "write_to_gold",
]
