from models.member import Member
from utils.file_handler import FileHandler

class MemberService:
    FILE = "members.json"

    def all(self):
        return FileHandler.load(self.FILE)

    def add(self, name, phone, email, goal, plan, join_date):
        members = self.all()
        member_id = f"M{len(members) + 1:04d}"
        member = Member(member_id, name, phone, email, goal, plan, join_date)
        members.append(member.to_dict())
        FileHandler.save(self.FILE, members)
        return member_id
