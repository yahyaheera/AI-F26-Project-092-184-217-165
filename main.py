import argparse
from typing import Optional

import pandas as pd

from scheduler.act import update_session_log, write_flashcards, write_study_plan
from scheduler.decide import score_and_allocate
from scheduler.perceive import perceive_environment

SYLLABUS_PATH = "data/syllabus.csv"
LOG_PATH = "data/session_log.csv"
PLAN_OUTPUT = "output/study_plan.md"
FLASHCARDS_OUTPUT = "output/flashcards.md"


def run_agent(daily_hours: float = 4.0, plan_days: int = 7, reference_date: Optional[str] = None) -> None:
    print("\n[1/3 PERCEIVE] Reading syllabus and session logs...")
    perception = perceive_environment(SYLLABUS_PATH, LOG_PATH, reference_date=reference_date)
    print(f"   -> Reference date: {perception['today'].strftime('%Y-%m-%d')}")
    print(f"   -> Topics loaded: {len(perception['syllabus'])}")
    print(f"   -> Completed hours counted: {perception['total_completed_hours']:.1f}h")
    print(f"   -> Outstanding missed backlog: {perception['total_missed_hours']:.1f}h")

    print("\n[2/3 DECIDE] Scoring urgency, mastery gap and memory decay...")
    ranked_df, schedule_df = score_and_allocate(perception, daily_hours=daily_hours, plan_days=plan_days)
    print("   -> Top 3 priority topics:")
    for i, row in ranked_df.head(3).iterrows():
        print(f"      {i + 1}. {row['topic']} ({row['course']}) - priority {row['priority_score']:.2f}")

    print("\n[3/3 ACT] Writing plan, flashcards and updating session log...")
    write_study_plan(ranked_df, schedule_df, perception, daily_hours, PLAN_OUTPUT)
    count = write_flashcards(ranked_df, FLASHCARDS_OUTPUT)
    update_session_log(perception["session_log"], schedule_df, LOG_PATH)
    print(f"   -> Schedule:   {PLAN_OUTPUT}")
    print(f"   -> Flashcards: {FLASHCARDS_OUTPUT} ({count} topics)")
    print(f"   -> Log:        {LOG_PATH}\n")


def log_session_status() -> None:
    df = pd.read_csv(LOG_PATH)
    planned = df[df["status"] == "planned"]
    if planned.empty:
        print("\nNo 'planned' sessions found. Run the scheduler first.\n")
        return

    print("\nPlanned sessions:")
    for idx, row in planned.head(15).iterrows():
        print(f"  [{idx}] {row['date']} | {row['course']} - {row['topic']} ({row['planned_hours']}h)")

    try:
        row_id = int(input("\nRow index to update: ").strip())
        if row_id not in planned.index:
            print("That row is not a planned session.\n")
            return
        new_status = input("New status (completed / missed): ").strip().lower()
        if new_status not in {"completed", "missed"}:
            print("Status must be 'completed' or 'missed'.\n")
            return
        df.at[row_id, "status"] = new_status
        df.to_csv(LOG_PATH, index=False)
        print(f"Row [{row_id}] set to '{new_status}'. Re-run option 1 to adapt the plan.\n")
    except ValueError:
        print("Invalid input.\n")


def interactive_menu() -> None:
    while True:
        print("=== Autonomous Study & Exam Revision Scheduler ===")
        print("1. Generate / recompute study plan and flashcards")
        print("2. Mark a session as completed or missed")
        print("3. Exit")
        choice = input("Select an option (1-3): ").strip()

        if choice == "1":
            raw = input("Daily study hours [default 4.0]: ").strip()
            try:
                hours = float(raw) if raw else 4.0
            except ValueError:
                print("Please enter a number.\n")
                continue
            run_agent(daily_hours=hours)
        elif choice == "2":
            log_session_status()
        elif choice == "3":
            print("Goodbye!")
            break
        else:
            print("Please enter 1, 2, or 3.\n")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Autonomous Study & Exam Revision Scheduler")
    parser.add_argument("--auto", action="store_true", help="Run non-interactively")
    parser.add_argument("--hours", type=float, default=4.0, help="Daily study hours cap (default 4.0)")
    parser.add_argument("--days", type=int, default=7, help="Days to schedule (default 7)")
    parser.add_argument("--date", type=str, default=None, help="Override today's date (YYYY-MM-DD)")
    args = parser.parse_args()

    if args.auto:
        run_agent(daily_hours=args.hours, plan_days=args.days, reference_date=args.date)
    else:
        interactive_menu()
