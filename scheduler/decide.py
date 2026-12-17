"""Decide layer: score every topic and allocate study blocks."""
from __future__ import annotations

from datetime import timedelta

import numpy as np
import pandas as pd


def score_and_allocate(
    perception: dict,
    daily_hours: float = 4.0,
    plan_days: int = 7,
    max_block: float = 2.0,
) -> tuple[pd.DataFrame, pd.DataFrame]:
    today: pd.Timestamp = perception["today"]
    df = perception["syllabus"].merge(perception["progress"], on=["course", "topic"], how="left")
    df["completed_hours"] = df["completed_hours"].fillna(0.0)
    df["missed_backlog_hours"] = df["missed_backlog_hours"].fillna(0.0)

    # Exams that already happened are no longer revised.
    df = df[df["exam_date"] >= today].reset_index(drop=True)

    # A completed session counts as a fresh review.
    df["effective_last_reviewed"] = df[["last_reviewed", "last_done"]].max(axis=1)

    days_left = (df["exam_date"] - today).dt.days.clip(lower=1)
    df["days_to_exam"] = days_left
    df["days_since_review"] = (today - df["effective_last_reviewed"]).dt.days.clip(lower=0)

    urgency = np.clip(100.0 / np.sqrt(days_left), 0, 100)
    mastery_gap = 100.0 - df["quiz_score"]
    decay = (1.0 - np.exp(-df["days_since_review"] / 7.0)) * 100.0   # forgetting curve
    difficulty = (df["difficulty"] / 5.0) * 100.0
    backlog_bonus = np.where(df["missed_backlog_hours"] > 0, 15.0, 0.0)

    df["priority_score"] = np.round(
        0.35 * urgency + 0.30 * mastery_gap + 0.20 * decay + 0.15 * difficulty + backlog_bonus, 2
    )
    df["active_recall"] = df["quiz_score"] < 60

    # Hours still needed: estimate minus work done, but never less than the unmade-up missed hours.
    remaining = (df["estimated_hours"] - df["completed_hours"]).clip(lower=0)
    df["required_hours"] = np.round(np.maximum(remaining, df["missed_backlog_hours"]), 2)

    ranked_df = df.sort_values(
        by=["priority_score", "days_to_exam"], ascending=[False, True]
    ).reset_index(drop=True)

    schedule_rows = []
    remaining_hours = {i: float(r.required_hours) for i, r in ranked_df.iterrows()}

    for day_offset in range(plan_days):
        current_day = today + timedelta(days=day_offset)
        available = float(daily_hours)

        for idx, row in ranked_df.iterrows():
            if available <= 0.0:
                break
            if remaining_hours[idx] <= 0.0 or current_day >= row["exam_date"]:
                continue

            alloc = round(min(available, remaining_hours[idx], max_block), 2)
            if alloc <= 0.0:
                continue

            schedule_rows.append({
                "date": current_day.strftime("%Y-%m-%d"),
                "day_name": current_day.strftime("%A"),
                "course": row["course"],
                "topic": row["topic"],
                "allocated_hours": alloc,
                "priority_score": row["priority_score"],
                "study_mode": "Active Recall + Flashcards" if row["active_recall"] else "Spaced Review",
                "exam_date": row["exam_date"].strftime("%Y-%m-%d"),
            })
            available = round(available - alloc, 2)
            remaining_hours[idx] = round(remaining_hours[idx] - alloc, 2)

    schedule_df = pd.DataFrame(
        schedule_rows,
        columns=["date", "day_name", "course", "topic", "allocated_hours",
                 "priority_score", "study_mode", "exam_date"],
    )
    return ranked_df, schedule_df
