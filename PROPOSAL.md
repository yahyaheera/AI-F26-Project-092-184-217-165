# Project Title

<!-- Copy this whole file into PROPOSAL.md in your repository. Replace every [square bracket]
     with your own text, then delete all of these comments. -->

## Team

| Name        | Roll Number        | GitHub                        |
| ----------- | ------------------ | ----------------------------- |
| [Full name] | [Full roll number] | [https://github.com/username] |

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

## Tools and Libraries

| Need              | What we will use                        |
| ----------------- | --------------------------------------- |
| [Getting data]    | [e.g. requests, BeautifulSoup]          |
| [Processing]      | [e.g. Pandas, NumPy]                    |
| [Decision making] | [e.g. rules, a local model, OpenRouter] |
| [Output]          | [e.g. terminal, a file, Pygame window]  |

**How to run it:** [The exact commands someone would type after cloning, for example `pip install -r requirements.txt` then `python main.py`.]

## Constraints Check

- [ ] Runs from a Python script on a local computer
- [ ] Does not use n8n, Zapier, GitHub Actions or a hosting service
- [ ] Setup steps will be in the README and `requirements.txt` is included
- [ ] No API keys are committed (`.env` is in `.gitignore`, `.env.example` is included)
- [ ] Can be shown working in about five minutes

## Plan

| Milestone | Goal                                              | Owner    |
| --------- | ------------------------------------------------- | -------- |
| 1         | [Smallest version that runs end to end]           | [Name]   |
| 2         | [Main feature]                                    | [Name]   |
| 3         | [Second feature or polish]                        | [Name]   |
| 4         | [README, testing on a fresh clone, demo practice] | Everyone |

## Risks

| What could go wrong                     | What we will do about it                      |
| --------------------------------------- | --------------------------------------------- |
| [e.g. the website changes or blocks us] | [e.g. save sample pages locally to demo from] |
| [e.g. we run out of time]               | [e.g. we will cut feature X first]            |
