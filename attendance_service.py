from datetime import datetime
from utils.file_handler import FileHandler

class AttendanceService:
    FILE = "attendance.json"

    def check_in(self, member_id):
        records = FileHandler.load(self.FILE)
        now = datetime.now()
        records.append({
            "member_id": member_id,
            "date": now.date().isoformat(),
            "check_in": now.strftime("%H:%M:%S")
        })
        FileHandler.save(self.FILE, records)

    def all(self):
        return FileHandler.load(self.FILE)
