import os
from typing import List

#import pytesseract
#from pdf2image import convert_from_path
from pypdf import PdfReader

from loaders.document_loader import DocumentLoader
from models.document_record import (
    DocumentRecord,
    generate_document_id,
)


class PdfLoader(DocumentLoader):

    def load(self, source: str) -> list[DocumentRecord]:

        if not os.path.exists(source):
            raise FileNotFoundError(
                f"PDF file not found at: {source}"
            )

        records: List[DocumentRecord] = []
        reader = PdfReader(source)

        for page_num, page in enumerate(reader.pages, start=1):

            text_content = page.extract_text() or ""

            if len(text_content.strip()) < 20:
                text_content = self._ocr_fallback(
                    source,
                    page_num
                )

            if not text_content.strip():
                continue

            document_id = generate_document_id(
                source=source,
                content=text_content,
                scope_key=str(page_num)
            )

            records.append(
                DocumentRecord(
                    document_id=document_id,
                    content=text_content.strip(),
                    source=source,
                    metadata={
                        "page": page_num,
                        "total_pages": len(reader.pages),
                        "file_type": "pdf",
                        "extraction_method": (
                            "ocr"
                            if len((page.extract_text() or "").strip()) < 20
                            else "native"
                        )
                    }
                )
            )

        return records

    # def _ocr_fallback(
    #     self,
    #     source: str,
    #     page_num: int
    # ) -> str:

    #     images = convert_from_path(
    #         source,
    #         first_page=page_num,
    #         last_page=page_num
    #     )

    #     if not images:
    #         return ""

    #     return pytesseract.image_to_string(
    #         images[0]
    #     ).strip()