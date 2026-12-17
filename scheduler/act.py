"""Act layer: write the study plan, flashcards and update the session log."""
from __future__ import annotations

import os

import pandas as pd

from .flashcard_bank import cards_for


def _ensure_dir(path: str) -> None:
    folder = os.path.dirname(path)
    if folder:
        os.makedirs(folder, exist_ok=True)


def write_study_plan(ranked_df, schedule_df, perception, daily_hours, output_path) -> None:
    _ensure_dir(output_path)
    lines = [
        "# Autonomous Study & Exam Revision Plan",
        "",
        f"- **Generated On:** {perception['today'].strftime('%Y-%m-%d')}",
        f"- **Daily Study Cap:** {daily_hours:.1f} hours/day",
        f"- **Outstanding Missed Backlog:** {perception['total_missed_hours']:.1f} hours",
        f"- **Hours Completed Since Last Review:** {perception['total_completed_hours']:.1f} hours",
        "",
        "## 1. Topic Priority Ranking",
        "",
        "| Rank | Course | Topic | Exam Date | Quiz Score | Days Since Review | Hours Left | Priority | Mode |",
        "| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |",
    ]
    for idx, row in ranked_df.iterrows():
        mode = "Active Recall" if row["active_recall"] else "Spaced Review"
        lines.append(
            f"| {idx + 1} | {row['course']} | {row['topic']} | {row['exam_date'].strftime('%Y-%m-%d')} | "
            f"{int(row['quiz_score'])}% | {int(row['days_since_review'])}d | {row['required_hours']:.1f}h | "
            f"**{row['priority_score']:.2f}** | {mode} |"
        )

    lines.extend(["", "## 2. Day-by-Day Revision Schedule", ""])
    if schedule_df.empty:
        lines.append("_No upcoming study blocks needed before exam dates._")
    else:
        for (date_str, day_name), group in schedule_df.groupby(["date", "day_name"], sort=True):
            lines.append(f"### {date_str} ({day_name}) - Total: {group['allocated_hours'].sum():.1f} hrs")
            lines.append("")
            lines.append("| Course | Topic | Hours | Study Strategy | Exam Date |")
            lines.append("| :--- | :--- | :--- | :--- | :--- |")
            for _, item in group.iterrows():
                lines.append(
                    f"| {item['course']} | {item['topic']} | {item['allocated_hours']:.1f}h | "
                    f"{item['study_mode']} | {item['exam_date']} |"
                )
            lines.append("")

    with open(output_path, "w", encoding="utf-8") as f:
        f.write("\n".join(lines) + "\n")


def write_flashcards(ranked_df, output_path) -> int:
    _ensure_dir(output_path)
    weak_df = ranked_df[ranked_df["active_recall"]]
    lines = [
        "# Targeted Active-Recall Flashcards (Mastery < 60%)",
        "",
        "Answer each question from memory first, then expand the answer to check.",
        "",
    ]
    if weak_df.empty:
        lines.append("All topics currently have >= 60% quiz mastery. Keep up your spaced reviews!")
    else:
        for rank, (_, row) in enumerate(weak_df.iterrows(), start=1):
            lines.append(f"## {rank}. {row['topic']} ({row['course']})")
            lines.append(f"Quiz mastery: {int(row['quiz_score'])}% | Exam: {row['exam_date'].strftime('%Y-%m-%d')}")
            lines.append("")
            for n, (q, a) in enumerate(cards_for(row["topic"]), start=1):
                lines.append(f"**Q{n}.** {q}")
                lines.append("")
                lines.append(f"<details><summary>Answer</summary>{a}</details>")
                lines.append("")

    with open(output_path, "w", encoding="utf-8") as f:
        f.write("\n".join(lines) + "\n")
    return len(weak_df)


def update_session_log(log_df, schedule_df, log_path) -> None:
    """Replace old 'planned' rows with the new plan (idempotent, history is kept)."""
    _ensure_dir(log_path)
    kept = log_df[log_df["status"] != "planned"].copy()
    kept["date"] = kept["date"].dt.strftime("%Y-%m-%d")

    new_entries = pd.DataFrame({
        "date": schedule_df["date"],
        "course": schedule_df["course"],
        "topic": schedule_df["topic"],
        "planned_hours": schedule_df["allocated_hours"],
        "status": "planned",
    })
    updated = pd.concat([kept, new_entries], ignore_index=True)
    updated.to_csv(log_path, index=False)
