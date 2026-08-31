from loaders.document_loader import DocumentLoader
from loaders.pdf_loader import PdfLoader
#from loaders.excel_loader import ExcelLoader
#from loaders.docx_loader import DocxLoader


class LoaderFactory:
    """Creates/selects the appropriate DocumentLoader."""

    def __init__(
        self,
        pdf_loader: PdfLoader,
       # excel_loader: ExcelLoader,
        #docx_loader: DocxLoader,
    ):
        self._loaders: dict[str, DocumentLoader] = {
            "pdf": pdf_loader,
            #"excel": excel_loader,
            #"docx": docx_loader,
        }

    def get_loader(self, file_type: str) -> DocumentLoader:
        loader = self._loaders.get(file_type)

        if loader is None:
            raise ValueError(
                f"No loader registered for file type: {file_type}"
            )

        return loader