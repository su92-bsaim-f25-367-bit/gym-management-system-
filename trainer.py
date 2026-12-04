from models.person import Person

class Trainer(Person):
    def __init__(self, person_id, name, phone, email="", specialization="General"):
        super().__init__(person_id, name, phone, email)
        self.specialization = specialization

    @property
    def role(self):
        return "Trainer"

    def to_dict(self):
        data = super().to_dict()
        data["specialization"] = self.specialization
        return data
