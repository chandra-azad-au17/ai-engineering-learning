from models.chunk import Chunk
from models.memory_record import MemoryRecord


class PromptService:
    """Builds grounded prompts for RAG responses."""

    def build_prompt(
        self,
        question: str,
        history: list[MemoryRecord],
        chunks: list[Chunk],
    ) -> str:

        context = self._format_context(chunks)
        conversation_history = self._format_history(history)

        return f"""
You are an enterprise AI assistant.

Answer the user's question using ONLY the retrieved context.

If the answer cannot be found in the retrieved context, clearly say that you do not have enough information.

Do not invent facts, policies, numbers, or information.

Conversation History:
{conversation_history}

Retrieved Context:
{context}

User Question:
{question}

Answer:
""".strip()

    def _format_context(
        self,
        chunks: list[Chunk],
    ) -> str:

        if not chunks:
            return "No relevant context was retrieved."

        formatted_chunks = []

        for chunk in chunks:

            source = chunk.metadata.get(
                "source",
                "unknown"
            )

            formatted_chunks.append(
                f"""
[Chunk ID: {chunk.chunk_id}]
[Source: {source}]

{chunk.text}
""".strip()
            )

        return "\n\n---\n\n".join(formatted_chunks)

    def _format_history(
        self,
        history: list[MemoryRecord],
    ) -> str:

        if not history:
            return "No previous conversation."

        formatted_messages = []

        for record in history:

            formatted_messages.append(
                f"""
User: {record.question}
Assistant: {record.answer}
""".strip()
            )

        return "\n\n".join(formatted_messages)