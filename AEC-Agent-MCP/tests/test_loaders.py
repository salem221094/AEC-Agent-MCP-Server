from unittest.mock import patch, mock_open
from pathlib import Path
from llama_index.core import Document
from loaders.text_loader import load_text
from loaders.ifc_loader import load_ifc


@patch("builtins.open", new_callable=mock_open, read_data="test content")
def test_load_text(mock_file):
    """
    Test that the text loader correctly reads a text file and returns a Document.
    """
    file_path = Path("dummy.txt")
    documents = load_text(file_path)
    assert len(documents) == 1
    assert isinstance(documents[0], Document)
    assert documents[0].text == "test content"
    assert documents[0].metadata["file_path"] == str(file_path)


@patch("ifcopenshell.open")
def test_load_ifc(mock_ifc_open):
    """
    Test that the IFC loader correctly processes an IFC file and returns a Document.
    """
    # Mock the IFC file and its contents
    mock_ifc_file = mock_ifc_open.return_value
    mock_project = mock_ifc_file.by_type.return_value[0]
    mock_project.Name = "Test Project"
    mock_project.LongName = "Test Project Long Name"
    mock_project.Description = "Test Project Description"
    mock_ifc_file.by_type.side_effect = [[mock_project], [], []]

    file_path = Path("dummy.ifc")
    documents = load_ifc(file_path)
    assert len(documents) == 1
    assert isinstance(documents[0], Document)
    assert "IFC Project: Test Project" in documents[0].text
    assert documents[0].metadata["file_path"] == str(file_path)
