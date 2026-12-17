"""Perceive layer: load, validate and summarise the student's data."""
from __future__ import annotations

import os
from datetime import datetime
from typing import Optional

import pandas as pd

SYLLABUS_COLS = [
    "course", "topic", "difficulty", "exam_date",
    "quiz_score", "last_reviewed", "estimated_hours",
]
LOG_COLS = ["date", "course", "topic", "planned_hours", "status"]
VALID_STATUSES = {"planned", "completed", "missed"}


def load_syllabus(filepath: str) -> pd.DataFrame:
    if not os.path.exists(filepath):
        raise FileNotFoundError(f"Syllabus file not found: {filepath}")

    df = pd.read_csv(filepath)
    missing = set(SYLLABUS_COLS) - set(df.columns)
    if missing:
        raise ValueError(f"syllabus.csv is missing columns: {sorted(missing)}")

    df["exam_date"] = pd.to_datetime(df["exam_date"], format="%Y-%m-%d")
    df["last_reviewed"] = pd.to_datetime(df["last_reviewed"], format="%Y-%m-%d")
    df["quiz_score"] = pd.to_numeric(df["quiz_score"], errors="raise").clip(0, 100)
    df["difficulty"] = pd.to_numeric(df["difficulty"], errors="raise").clip(1, 5)
    df["estimated_hours"] = pd.to_numeric(df["estimated_hours"], errors="raise").clip(0.5, 10.0)
    return df[SYLLABUS_COLS]


def load_session_log(filepath: str) -> pd.DataFrame:
    if not os.path.exists(filepath):
        empty = pd.DataFrame(columns=LOG_COLS)
        empty["date"] = pd.to_datetime(empty["date"])
        return empty

    df = pd.read_csv(filepath)
    missing = set(LOG_COLS) - set(df.columns)
    if missing:
        raise ValueError(f"session_log.csv is missing columns: {sorted(missing)}")

    df["date"] = pd.to_datetime(df["date"], format="%Y-%m-%d")
    df["status"] = df["status"].astype(str).str.strip().str.lower()
    df["planned_hours"] = pd.to_numeric(df["planned_hours"], errors="coerce").fillna(0.0)
    bad = set(df["status"]) - VALID_STATUSES
    if bad:
        raise ValueError(f"session_log.csv has unknown status values: {sorted(bad)}")
    return df[LOG_COLS]


def summarise_progress(syllabus: pd.DataFrame, log: pd.DataFrame) -> pd.DataFrame:
    """Per-topic progress derived from the session log.

    completed_hours: hours completed after the topic's syllabus `last_reviewed`.
    last_done: date of the most recent completed session (counts as a review).
    missed_backlog_hours: missed hours not yet made up by a later completed session.
    """
    rows = []
    for s in syllabus.itertuples():
        t = log[(log["course"] == s.course) & (log["topic"] == s.topic)]
        done = t[(t["status"] == "completed") & (t["date"] > s.last_reviewed)]
        missed = t[t["status"] == "missed"]

        backlog = 0.0
        if not missed.empty:
            made_up = t[(t["status"] == "completed") & (t["date"] >= missed["date"].min())]
            backlog = max(0.0, float(missed["planned_hours"].sum()) - float(made_up["planned_hours"].sum()))

        rows.append({
            "course": s.course,
            "topic": s.topic,
            "completed_hours": float(done["planned_hours"].sum()),
            "last_done": done["date"].max() if not done.empty else pd.NaT,
            "missed_backlog_hours": round(backlog, 2),
        })
    return pd.DataFrame(rows, columns=["course", "topic", "completed_hours", "last_done", "missed_backlog_hours"])


def perceive_environment(syllabus_path: str, log_path: str, reference_date: Optional[str] = None) -> dict:
    today = (
        pd.to_datetime(reference_date, format="%Y-%m-%d")
        if reference_date
        else pd.to_datetime(datetime.now().strftime("%Y-%m-%d"))
    )
    syllabus_df = load_syllabus(syllabus_path)
    log_df = load_session_log(log_path)
    progress = summarise_progress(syllabus_df, log_df)

    return {
        "today": today,
        "syllabus": syllabus_df,
        "session_log": log_df,
        "progress": progress,
        "total_missed_hours": float(progress["missed_backlog_hours"].sum()),
        "total_completed_hours": float(progress["completed_hours"].sum()),
    }
