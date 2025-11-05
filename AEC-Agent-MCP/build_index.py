import os
from pathlib import Path
from llama_index.core import (
    StorageContext,
    KnowledgeGraphIndex,
    MultiModalVectorStoreIndex,
)
from llama_index.core.graph_store import SimpleGraphStore
from llama_index.llms.openai import OpenAI
from llama_index.embeddings.openai import OpenAIEmbedding
from loaders.text_loader import load_text
from loaders.ifc_loader import load_ifc
from loaders.image_loader import load_image

# Define paths
DATA_DIR = Path("data")
STORAGE_DIR = Path("storage")
GRAPH_STORAGE_DIR = STORAGE_DIR / "graph"
MULTIMODAL_STORAGE_DIR = STORAGE_DIR / "multimodal"


def main():
    """
    Builds the knowledge graph and multi-modal indexes from the data in the data/ directory.
    """
    # Create storage directories if they don't exist
    STORAGE_DIR.mkdir(exist_ok=True)
    GRAPH_STORAGE_DIR.mkdir(exist_ok=True)
    MULTIMODAL_STORAGE_DIR.mkdir(exist_ok=True)

    # Load documents
    text_docs = []
    image_docs = []
    for file_path in DATA_DIR.iterdir():
        if file_path.suffix == ".txt":
            text_docs.extend(load_text(file_path))
        elif file_path.suffix == ".ifc":
            text_docs.extend(load_ifc(file_path))
        elif file_path.suffix == ".png":
            image_docs.extend(load_image(file_path))

    # Initialize models
    llm = OpenAI(model="gpt-4-turbo", temperature=0)
    embed_model = OpenAIEmbedding(model="text-embedding-3-small")

    # Build and persist the knowledge graph index
    print("Building knowledge graph index...")
    graph_store = SimpleGraphStore()
    storage_context = StorageContext.from_defaults(graph_store=graph_store)
    kg_index = KnowledgeGraphIndex.from_documents(
        documents=text_docs,
        storage_context=storage_context,
        max_triplets_per_chunk=2,
        llm=llm,
        embed_model=embed_model,
        include_embeddings=True,
    )
    kg_index.storage_context.persist(persist_dir=GRAPH_STORAGE_DIR)
    print(f"Knowledge graph index built and persisted to {GRAPH_STORAGE_DIR}")

    # Build and persist the multi-modal index
    print("Building multi-modal index...")
    mm_index = MultiModalVectorStoreIndex.from_documents(
        documents=image_docs,
    )
    mm_index.storage_context.persist(persist_dir=MULTIMODAL_STORAGE_DIR)
    print(f"Multi-modal index built and persisted to {MULTIMODAL_STORAGE_DIR}")


if __name__ == "__main__":
    # This requires an OPENAI_API_KEY environment variable to be set
    if not os.getenv("OPENAI_API_KEY"):
        print("Please set the OPENAI_API_KEY environment variable.")
    else:
        main()
