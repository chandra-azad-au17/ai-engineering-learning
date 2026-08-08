from models.memory_record import MemoryRecord
class MemoryService():

    def __init__(self):
        self.memory = {}

    def save(self, record: MemoryRecord):

        if record.session_id not in self.memory:
            self.memory[record.session_id] = []
        self.memory[record.session_id].append(record)


    def get_history(self, session_id:str):
        
        raw_history = self.memory.get(session_id,[])
        return raw_history


    def clear_session(self, session_id:str):
        remove_session_id = self.memory.pop(session_id, "session_not_found")
        return remove_session_id