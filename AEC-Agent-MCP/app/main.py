from contextlib import asynccontextmanager
from fastapi import FastAPI, Depends, HTTPException, Security
from fastapi.security import APIKeyHeader
from pydantic import BaseModel
import structlog
from app.config import settings
from app.logging_config import setup_logging
from llama_index.core import StorageContext, load_index_from_storage
from llama_index.core.query_engine import KnowledgeGraphQueryEngine
from llama_index.core.indices import MultiModalVectorStoreIndex
from llama_index.multi_modal_llms.openai import OpenAIMultiModal

# -- App Setup --
setup_logging()
log = structlog.get_logger()

# -- Global variables for indexes --
kg_index = None
mm_index = None
graph_storage_context = None

@asynccontextmanager
async def lifespan(app: FastAPI):
    """
    Handles startup and shutdown events for the application.
    """
    global kg_index, mm_index, graph_storage_context
    log.info("Application startup...")

    # -- Load Indexes (at startup) --
    STORAGE_DIR = "storage"
    GRAPH_STORAGE_DIR = f"{STORAGE_DIR}/graph"
    MULTIMODAL_STORAGE_DIR = f"{STORAGE_DIR}/multimodal"

    try:
        # Load knowledge graph index
        graph_storage_context = StorageContext.from_defaults(persist_dir=GRAPH_STORAGE_DIR)
        kg_index = load_index_from_storage(graph_storage_context)
        log.info("Knowledge graph index loaded successfully.")

        # Load multi-modal index
        mm_storage_context = StorageContext.from_defaults(persist_dir=MULTIMODAL_STORAGE_DIR)
        mm_index = load_index_from_storage(mm_storage_context)
        log.info("Multi-modal index loaded successfully.")

    except FileNotFoundError:
        log.error("index_not_found", detail="Indexes not found. Please run build_index.py first.")

    yield

    # -- Shutdown logic --
    log.info("Application shutdown.")


app = FastAPI(title="AEC-Agent-MCP", lifespan=lifespan)

# -- API Key Authentication --
API_KEY_HEADER = APIKeyHeader(name="X-API-Key")

def get_api_key(api_key_header: str = Security(API_KEY_HEADER)):
    """
    Retrieves and validates the API key from the request header.
    """
    if api_key_header == settings.API_KEY:
        return api_key_header
    else:
        log.warning("invalid_api_key", received_key=api_key_header)
        raise HTTPException(status_code=403, detail="Could not validate credentials")

# -- Data Models --
class QueryRequest(BaseModel):
    query: str

class RelationshipResponse(BaseModel):
    response: str

class VisualResponse(BaseModel):
    response: str

# -- API Endpoints --
@app.get("/health")
def health_check():
    """
    Health check endpoint.
    """
    return {"status": "ok"}

@app.post("/query/relationships", response_model=RelationshipResponse)
def query_relationships(request: QueryRequest, api_key: str = Depends(get_api_key)):
    """
    Query the knowledge graph for relationships.
    """
    if not kg_index:
        raise HTTPException(status_code=500, detail="Knowledge graph index not loaded.")

    query_engine = KnowledgeGraphQueryEngine(
        storage_context=graph_storage_context,
        index=kg_index,
        verbose=True,
    )
    response = query_engine.query(request.query)
    return {"response": str(response)}

@app.post("/query/drawing-visuals", response_model=VisualResponse)
def query_drawing_visuals(request: QueryRequest, api_key: str = Depends(get_api_key)):
    """
    Query the multi-modal index for visual information.
    """
    if not mm_index:
        raise HTTPException(status_code=500, detail="Multi-modal index not loaded.")

    openai_mm_llm = OpenAIMultiModal(model="gpt-4o", max_new_tokens=1500)
    query_engine = mm_index.as_query_engine(
        multi_modal_llm=openai_mm_llm,
    )
    response = query_engine.query(request.query)
    return {"response": str(response)}
