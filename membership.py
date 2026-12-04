from datetime import date, timedelta

class Membership:
    DURATIONS = {"Monthly": 30, "Quarterly": 90, "Yearly": 365}

    def __init__(self, member_id, plan, start_date=None):
        self.member_id = member_id
        self.plan = plan
        self.start_date = start_date or date.today().isoformat()
        start = date.fromisoformat(self.start_date)
        self.end_date = (start + timedelta(days=self.DURATIONS.get(plan, 30))).isoformat()

    def to_dict(self):
        return {
            "member_id": self.member_id, "plan": self.plan,
            "start_date": self.start_date, "end_date": self.end_date
        }
