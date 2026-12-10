# Autonomous Study & Exam Revision Scheduler

## Team

| Name | Roll Number | GitHub |
| :--- | :--- | :--- |
| Muhammad Yahya | 24014119-092 | https://github.com/yahyaheera |
| Mantasha Rauf | 24014119-165 | https://github.com/manshay-21 |
| Hurr Abbas | 24014119-184 | https://github.com/hurrabbas0300-cmd |
| Areeba | 24014119-217 | https://github.com/areebanaeem217 |
| Ryaan Mirza | 24014119-123 | https://github.com/ryaanmirza115-hash |

## Idea

**One sentence:** An offline intelligent agent that reads a student's course syllabus, exam dates, and past quiz scores to calculate memory decay and dynamically build a prioritized daily revision plan.

**Who uses it and why:** University students preparing for multiple overlapping exams often waste study hours reviewing easy topics they already know while neglecting weak topics with approaching deadlines. Manually re-planning a schedule every time a study session is missed is tedious and error-prone. This agent solves that by automatically recalculating topic urgency and reassigning study blocks whenever progress changes.

## Agent Design

### Perceive
- Reads `syllabus.csv` containing course names, topic titles, difficulty weights (1–5), exam dates, and past quiz scores (0–100%).
- Reads `session_log.csv` containing daily available study hours and historical completed or missed study sessions.

### Decide
- Evaluates whether any previously scheduled study sessions were marked as missed and redistributes the backlog into remaining study days.
- Computes a composite priority score for each topic using **deadline urgency** (days remaining until the exam), **mastery gap** ($100 - \text{quiz score}$), and **spaced-repetition decay** (days elapsed since the last review).
- Classifies topics scoring below 60% mastery for high-priority active recall and flashcard generation, while assigning standard spaced review slots to higher-scoring topics.

### Act
- Generates a prioritized, day-by-day revision schedule saved to `study_plan.md`.
- Updates `session_log.csv` with newly assigned study blocks and exports targeted self-test questions for weak topics to `flashcards.md`.

### Agent Workflow Diagram

```mermaid
flowchart TD
    A[Start: Load syllabus.csv & session_log.csv] --> B[Perceive: Parse exam dates, quiz scores & missed hours]
    B --> C{Any missed sessions logged?}
    C -- Yes --> D[Recompute available capacity & carry over backlog]
    C -- No --> E[Use standard daily study hours]
    D --> F[Decide: Calculate Urgency, Mastery Gap & Decay Score]
    E --> F
    F --> G[Rank topics & allocate daily time blocks]
    G --> H{Topic mastery score < 60%?}
    H -- Yes --> I[Flag for Active Recall & generate flashcards]
    H -- No --> J[Schedule standard spaced review block]
    I --> K[Act: Write study_plan.md, flashcards.md & update logs]
    J --> K
    K --> L[End]

## Tools

- **Language:** Python 3.10+
- **Libraries:** `pandas` (CSV ingestion, schedule tables, and log updates), `numpy` (priority score calculation and memory-decay math), and Python standard libraries (`datetime`, `csv`, `argparse`, `os`).
- **Environment:** Runs 100% locally on any desktop via a terminal CLI with zero external API keys or paid hosting required.

## Plan

| Dates | Milestone | Owner(s) |
| :--- | :--- | :--- |
| Dec 9 – Dec 12 | Define `syllabus.csv` & `session_log.csv` schemas and build the data perception/validation module | `092`, `165` |
| Dec 13 – Dec 17 | Implement the urgency, mastery-gap, and spaced-repetition decay scoring engine | `184`, `217` |
| Dec 18 – Dec 21 | Build the Markdown output generator (`study_plan.md`, `flashcards.md`) and interactive CLI menu | `092`, `184`, `123` |
| Dec 22 – Dec 23 | Test on a fresh clone using `requirements.txt`, add sample datasets, and finalize `README.md` | All Members |

## Risks

- **Over-scheduling single days:** If multiple exams fall on the same week, the agent could overload a single day's study hours. *Mitigation:* Enforce a strict daily hour cap in the scheduler and spill overflow topics into earlier buffer days.
- **Malformed user CSV inputs:** Missing dates or invalid quiz scores could crash the parser. *Mitigation:* Validate input columns and date formats during the Perceive step with clear error messages.