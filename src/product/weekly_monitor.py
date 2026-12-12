"""Reusable Stage 5 weekly monitor helpers."""

from __future__ import annotations

import numpy as np


def cosine_similarity(vector_a, vector_b):
    a = np.asarray(vector_a, dtype=float)
    b = np.asarray(vector_b, dtype=float)
    denominator = np.linalg.norm(a) * np.linalg.norm(b)
    return 0.0 if denominator == 0 else float(np.dot(a, b) / denominator)


def week_report(country: str, week: str, weekly_type, weekly_country,
                events_eac=None):
    """Build the weekly report after reusable Spark tables are loaded.

    The parameter contract is shared by the notebook and reusable module.
    """
    raise RuntimeError("Complete the report by providing processed weekly tables")
