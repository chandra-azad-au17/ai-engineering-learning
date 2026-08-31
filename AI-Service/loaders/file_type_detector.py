from pathlib import Path


class FileTypeDetector:
    """Detects the logical document type from a source filename."""

    _SUPPORTED_TYPES = {
        ".pdf": "pdf",
        ".docx": "docx",
        ".xlsx": "excel",
        ".xls": "excel",
        ".csv": "csv",
        ".txt": "text",
    }

    def detect(self, source: str) -> str:
        """
        Returns the logical source type.

        Example:
            hr_policy.pdf -> "pdf"
            employees.xlsx -> "excel"
        """

        extension = Path(source).suffix.lower()

        file_type = self._SUPPORTED_TYPES.get(extension)

        if file_type is None:
            raise ValueError(
                f"Unsupported file type: {extension or 'unknown'}"
            )

        return file_type