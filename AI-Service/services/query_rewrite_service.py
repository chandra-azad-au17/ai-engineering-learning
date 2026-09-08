from models.memory_record import MemoryRecord
from services.llm_service import LLMService

class QueryRewriteService():
    def __init__(self,llm_service:LLMService):

        self._llm = llm_service


    async def rewrite(self, history:list[MemoryRecord], question:str) -> str:

        prompt=f"""
            Rewrite the user's question into a standalone search query.

            Use conversation history if necessary.

            Do not answer the question.

            Return only the rewritten query.

            Examples:

            How long before I can leave company?
            → notice period

            What healthcare benefits exist?
            → medical insurance benefits

            User Question:
            {question}
            and convertation history is: {history}
            Return only keywords.
            """

        query_rewrite_response = await self._llm.generate(prompt)

        return query_rewrite_response