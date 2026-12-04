from models.person import Person

class Member(Person):
    def __init__(self, person_id, name, phone, email="", goal="General fitness",
                 plan="Monthly", join_date=""):
        super().__init__(person_id, name, phone, email)
        self.goal = goal
        self.plan = plan
        self.join_date = join_date
        self.active = True

    @property
    def role(self):
        return "Member"

    def to_dict(self):
        data = super().to_dict()
        data.update({
            "goal": self.goal, "plan": self.plan,
            "join_date": self.join_date, "active": self.active
        })
        return data
