from pathlib import Path
from llama_index.core import Document
from llama_index.readers.file import ImageReader


def load_image(file_path: Path) -> list[Document]:
    """
    Loads an image file and returns a list of LlamaIndex Documents.
    """
    image_reader = ImageReader()
    return image_reader.load_data(file=file_path)
