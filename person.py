class Person:
    def __init__(self, person_id: str, name: str, phone: str, email: str = ""):
        self.person_id = person_id
        self.name = name
        self.phone = phone
        self.email = email

    @property
    def role(self) -> str:
        return "Person"

    def to_dict(self) -> dict:
        return {
            "person_id": self.person_id,
            "name": self.name,
            "phone": self.phone,
            "email": self.email,
            "role": self.role,
        }
