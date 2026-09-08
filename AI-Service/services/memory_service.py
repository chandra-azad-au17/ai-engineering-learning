from models.memory_record import MemoryRecord


class MemoryService:

    def __init__(self):
        self._memory: dict[str, list[MemoryRecord]] = {}

    def save(self, record: MemoryRecord) -> None:

        conversation_id = record.conversation_id

        if conversation_id not in self._memory:
            self._memory[conversation_id] = []

        self._memory[conversation_id].append(record)

    def get_history(
        self,
        conversation_id: str,
    ) -> list[MemoryRecord]:

        return self._memory.get(conversation_id, [])

    def clear_conversation(
        self,
        conversation_id: str,
    ) -> None:

        self._memory.pop(conversation_id, None)