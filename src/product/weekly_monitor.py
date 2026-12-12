"""Reusable Stage 5 weekly monitor helpers."""

from __future__ import annotations

import numpy as np


def cosine_similarity(vector_a, vector_b):
    a = np.asarray(vector_a, dtype=float)
    b = np.asarray(vector_b, dtype=float)
    denominator = np.linalg.norm(a) * np.linalg.norm(b)
    if denominator == 0:
        return 0.0
    return float(np.dot(a, b) / denominator)


def week_report(country: str, week: str, weekly_type, weekly_country,
                events_eac):
    """Return a weekly news-monitor record using reusable Spark tables."""
    from pyspark.sql import functions as F

    week_type = (weekly_type.filter(
        (F.col("country") == country) &
        (F.col("week") == F.lit(week).cast("date"))
    ).orderBy(F.desc("events")))
    top_types = week_type.limit(10).toPandas()

    country_week = weekly_country.filter(
        (F.col("country") == country) &
        (F.col("week") == F.lit(week).cast("date"))
    ).toPandas()
    tone = float(country_week["avg_tone"].iloc[0]) if len(country_week) else None

    week_events = events_eac.filter(
        (F.col("country") == country) &
        (F.col("week") == F.lit(week).cast("date"))
    )
    actor_frame = (week_events.select(F.col("Actor1Name").alias("actor"))
                   .union(week_events.select(F.col("Actor2Name").alias("actor")))
                   .filter(F.col("actor").isNotNull())
                   .groupBy("actor").count()
                   .orderBy(F.desc("count")).limit(10).toPandas())
    source_links = (week_events.select("SOURCEURL")
                    .filter(F.col("SOURCEURL").isNotNull())
                    .distinct().limit(3).toPandas()["SOURCEURL"].tolist())

    all_codes = [row.EventRootCode for row in
                 weekly_type.select("EventRootCode").distinct().collect()
                 if row.EventRootCode is not None]
    target_rows = week_type.select("EventRootCode", "share").toPandas()
    target_map = dict(zip(target_rows["EventRootCode"], target_rows["share"]))

    past_rows = weekly_type.filter(
        (F.col("country") == country) &
        (F.col("week") < F.lit(week).cast("date"))
    ).select("week", "EventRootCode", "share").toPandas()

    similar = []
    for past_week, group in past_rows.groupby("week"):
        past_map = dict(zip(group["EventRootCode"], group["share"]))
        target_vector = [target_map.get(code, 0.0) for code in all_codes]
        past_vector = [past_map.get(code, 0.0) for code in all_codes]
        similar.append((str(past_week), cosine_similarity(target_vector, past_vector)))
    similar.sort(key=lambda item: item[1], reverse=True)

    return {
        "country": country,
        "week": str(week),
        "top_event_types": top_types.to_dict("records"),
        "avg_tone": tone,
        "main_actors": actor_frame.to_dict("records"),
        "source_links": source_links,
        "similar_past_weeks": similar[:5]
    }
