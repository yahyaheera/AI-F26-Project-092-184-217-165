import os
import sys
import tempfile
import unittest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from scheduler.decide import score_and_allocate
from scheduler.perceive import perceive_environment

SYL = """course,topic,difficulty,exam_date,quiz_score,last_reviewed,estimated_hours
C1,T1,4,2026-12-22,40,2026-12-08,2.0
C1,T2,2,2026-12-24,90,2026-12-10,1.0
"""


def run(log_text, today="2026-12-16"):
    with tempfile.TemporaryDirectory() as d:
        s, l = os.path.join(d, "s.csv"), os.path.join(d, "l.csv")
        open(s, "w").write(SYL)
        open(l, "w").write(log_text)
        p = perceive_environment(s, l, today)
        return p, *score_and_allocate(p, daily_hours=4.0, plan_days=7)


HEADER = "date,course,topic,planned_hours,status\n"


class SchedulerTests(unittest.TestCase):
    def test_no_log_uses_full_estimate(self):
        _, ranked, sched = run(HEADER)
        self.assertAlmostEqual(sched[sched.topic == "T1"].allocated_hours.sum(), 2.0)

    def test_completed_reduces_hours_and_decay(self):
        _, base, _ = run(HEADER)
        _, ranked, sched = run(HEADER + "2026-12-15,C1,T1,1.0,completed\n")
        self.assertAlmostEqual(sched[sched.topic == "T1"].allocated_hours.sum(), 1.0)
        a = base[base.topic == "T1"].days_since_review.iloc[0]
        b = ranked[ranked.topic == "T1"].days_since_review.iloc[0]
        self.assertLess(b, a)

    def test_missed_backlog_adds_bonus_then_clears(self):
        p, ranked, _ = run(HEADER + "2026-12-16,C1,T1,1.5,missed\n")
        self.assertAlmostEqual(p["total_missed_hours"], 1.5)
        p2, _, _ = run(HEADER + "2026-12-16,C1,T1,1.5,missed\n2026-12-17,C1,T1,1.5,completed\n", "2026-12-18")
        self.assertAlmostEqual(p2["total_missed_hours"], 0.0)

    def test_never_schedules_on_or_after_exam(self):
        _, _, sched = run(HEADER, "2026-12-16")
        t1 = sched[sched.topic == "T1"]
        self.assertTrue((t1.date < "2026-12-22").all())

    def test_daily_cap_respected(self):
        _, _, sched = run(HEADER)
        self.assertTrue((sched.groupby("date").allocated_hours.sum() <= 4.0 + 1e-9).all())

    def test_past_exams_dropped(self):
        _, ranked, _ = run(HEADER, "2026-12-23")
        self.assertEqual(list(ranked.topic), ["T2"])


if __name__ == "__main__":
    unittest.main()
