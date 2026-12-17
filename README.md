# Autonomous Study & Exam Revision Scheduler

An offline agent that reads a syllabus, exam dates, quiz scores and a session log, then builds a prioritised
day-by-day revision plan and targeted active-recall flashcards.

## Architecture (Perceive -> Decide -> Act)
- **Perceive** (`scheduler/perceive.py`): validates `data/syllabus.csv` and `data/session_log.csv`, and works out
  per-topic completed hours and outstanding missed backlog.
- **Decide** (`scheduler/decide.py`): priority = 0.35 urgency + 0.30 mastery gap + 0.20 forgetting-curve decay
  + 0.15 difficulty (+15 if a missed session is not yet made up). Then allocates blocks under the daily hour cap.
- **Act** (`scheduler/act.py`): writes `output/study_plan.md`, `output/flashcards.md` (topics under 60% mastery)
  and refreshes the `planned` rows in `data/session_log.csv`.

### Adaptive behaviour
- A `completed` session reduces the hours still needed and counts as a fresh review (resets decay).
- A `missed` session adds a priority bonus and keeps the topic's hours until a later completed session makes it up.
- Re-running is idempotent: old `planned` rows are replaced, history is kept.
- Topics whose exam date has passed are dropped.

## Quick start (Windows PowerShell)
```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
python main.py --auto            # one-shot run
python main.py                   # interactive menu (mark sessions completed/missed, then recompute)
python -m unittest discover -s tests
```
Options: `--hours 3.5 --days 10 --date 2026-12-16`.

## Data formats
`syllabus.csv`: course, topic, difficulty (1-5), exam_date, quiz_score (0-100), last_reviewed, estimated_hours
`session_log.csv`: date, course, topic, planned_hours, status (`planned` | `completed` | `missed`)
Dates use `YYYY-MM-DD`. Add topic-specific flashcards in `scheduler/flashcard_bank.py`.

## Suggested team branches
| Branch | Files |
| :--- | :--- |
| muhammad-092 | `main.py`, `requirements.txt`, `README.md`, `scheduler/__init__.py` |
| mantasha-165 | `data/*.csv`, `scheduler/perceive.py` |
| hurrabbas-184 | `scheduler/act.py`, `scheduler/flashcard_bank.py` |
| areeba-217 | `scheduler/decide.py` |
| ryaan-123 | `tests/test_scheduler.py`, `output/*`, edge-case data |
