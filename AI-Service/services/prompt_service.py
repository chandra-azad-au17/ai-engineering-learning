from typing import List, Dict
from models.chunk import Chunk


class PromptService:

    def _format_context(self, chunks: List[Chunk]) -> str:
        if not chunks:
            return "No relevant context found."
        
        # Combine chunks into a single readable context block
        formatted_blocks = [f"- {chunk.text}" for chunk in chunks]
        return "\n".join(formatted_blocks)

    def build_prompt(
        self,
        history: List[Dict[str, str]],
        question: str,
        chunks: List[Chunk]
    ) -> str:
        context_str = self._format_context(chunks)

        formatted_prompt = f"""
You are a helpful assistant. Use the provided context to answer the user's question accurately.

Context:
{context_str}

User Question:
{question}
"""
        return formatted_prompt.strip()