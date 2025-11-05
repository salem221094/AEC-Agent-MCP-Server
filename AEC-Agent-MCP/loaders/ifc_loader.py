from pathlib import Path
from llama_index.core import Document
import ifcopenshell


def load_ifc(file_path: Path) -> list[Document]:
    """
    Loads an IFC file and extracts basic information.
    Returns a list containing a single LlamaIndex Document.
    """
    ifc_file = ifcopenshell.open(str(file_path))
    project = ifc_file.by_type("IfcProject")[0]

    text_content = f"IFC Project: {project.Name}\\n"
    text_content += f"Long Name: {project.LongName}\\n"
    text_content += f"Description: {project.Description}\\n"

    # Extract information about sites and buildings
    sites = ifc_file.by_type("IfcSite")
    for site in sites:
        text_content += f"Site: {site.Name}\\n"
        buildings = site.Buildings
        for building in buildings:
            text_content += f"  Building: {building.Name}\\n"

    # Extract information about walls
    walls = ifc_file.by_type("IfcWall")
    text_content += f"Number of walls: {len(walls)}\\n"

    return [Document(text=text_content, metadata={"file_path": str(file_path)})]
