class WorkoutPlan:
    def __init__(self, plan_id, member_id, title, details, trainer_id=""):
        self.plan_id = plan_id
        self.member_id = member_id
        self.title = title
        self.details = details
        self.trainer_id = trainer_id

    def to_dict(self):
        return {
            "plan_id": self.plan_id, "member_id": self.member_id,
            "title": self.title, "details": self.details,
            "trainer_id": self.trainer_id
        }
