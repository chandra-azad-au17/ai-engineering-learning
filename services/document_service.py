import os
from typing import List, Dict, Any, Optional
from pypdf import PdfReader
import pandas as pd
import docx
from sqlalchemy import create_engine, text

from models.document_record import DocumentRecord


class DocumentService:
    """Service responsible for loading various data sources into standard DocumentRecord objects."""

    def __init__(self):
        pass

    def load_pdf(self, file_path: str) -> List[DocumentRecord]:
        """Loads a PDF file and extracts each page as a DocumentRecord."""
        if not os.path.exists(file_path):
            raise FileNotFoundError(f"PDF file not found at: {file_path}")

        records: List[DocumentRecord] = []
        reader = PdfReader(file_path)

        for page_num, page in enumerate(reader.pages, start=1):
            text_content = page.extract_text() or ""
            if text_content.strip():
                records.append(
                    DocumentRecord(
                        content=text_content.strip(),
                        source=file_path,
                        metadata={
                            "page": page_num,
                            "total_pages": len(reader.pages),
                            "file_type": "pdf"
                        }
                    )
                )
        return records

    def load_excel(self, file_path: str, sheet_name: Optional[str] = None) -> List[DocumentRecord]:
        """Loads an Excel spreadsheet and converts each row/sheet into DocumentRecords."""
        if not os.path.exists(file_path):
            raise FileNotFoundError(f"Excel file not found at: {file_path}")

        records: List[DocumentRecord] = []
        # Read all sheets if no specific sheet is specified
        sheets = pd.read_excel(file_path, sheet_name=sheet_name)

        if isinstance(sheets, dict):
            for s_name, df in sheets.items():
                records.extend(self._dataframe_to_records(df, source=file_path, sheet_name=s_name))
        else:
            records.extend(self._dataframe_to_records(sheets, source=file_path, sheet_name=sheet_name or "Sheet1"))

        return records

    def load_doc(self, file_path: str) -> List[DocumentRecord]:
        """Loads a Word (.docx) document and extracts text paragraph by paragraph or entirely."""
        if not os.path.exists(file_path):
            raise FileNotFoundError(f"DOCX file not found at: {file_path}")

        doc = docx.Document(file_path)
        paragraphs = [p.text.strip() for p in doc.paragraphs if p.text.strip()]
        full_text = "\n\n".join(paragraphs)

        if not full_text:
            return []

        return [
            DocumentRecord(
                content=full_text,
                source=file_path,
                metadata={
                    "paragraph_count": len(paragraphs),
                    "file_type": "docx"
                }
            )
        ]

    def load_dbdata(
        self,
        connection_string: str,
        query: str,
        content_column: str,
        params: Optional[Dict[str, Any]] = None
    ) -> List[DocumentRecord]:
        """Executes a SQL query and constructs DocumentRecords from database rows."""
        engine = create_engine(connection_string)
        records: List[DocumentRecord] = []

        with engine.connect() as connection:
            result = connection.execute(text(query), params or {})
            rows = result.mappings().all()

            for row in rows:
                row_dict = dict(row)
                content = str(row_dict.pop(content_column, ""))

                records.append(
                    DocumentRecord(
                        content=content,
                        source=f"db://{connection_string.split('@')[-1]}",  # Avoid logging passwords
                        metadata={
                            "row_data": row_dict,
                            "file_type": "database"
                        }
                    )
                )
        return records

    def _dataframe_to_records(
        self,
        df: pd.DataFrame,
        source: str,
        sheet_name: str
    ) -> List[DocumentRecord]:
        """Helper to convert a pandas DataFrame into DocumentRecords."""
        records: List[DocumentRecord] = []
        df = df.fillna("")  # Replace NaN with empty string

        for index, row in df.iterrows():
            row_dict = row.to_dict()
            # Combine non-empty row values into a key-value text block
            content_str = "\n".join([f"{k}: {v}" for k, v in row_dict.items() if str(v).strip()])

            if content_str.strip():
                records.append(
                    DocumentRecord(
                        content=content_str,
                        source=source,
                        metadata={
                            "sheet_name": sheet_name,
                            "row_index": index,
                            "file_type": "excel"
                        }
                    )
                )
        return records