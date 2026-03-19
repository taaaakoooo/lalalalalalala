from fastapi import APIRouter

from app.schemas.knowledge_base import AnswerRequest, AnswerResponse, SearchRequest, SearchResponse
from app.services.knowledge_base_service import KnowledgeBaseService

router = APIRouter()
kb_service = KnowledgeBaseService()


@router.post("/search/fulltext", response_model=SearchResponse)
async def fulltext_search(request: SearchRequest) -> SearchResponse:
    results = kb_service.fulltext_search(request.query, request.top_k, request.document_id)
    return SearchResponse(mode="fulltext", query=request.query, results=results)


@router.post("/search/semantic", response_model=SearchResponse)
async def semantic_search(request: SearchRequest) -> SearchResponse:
    results = kb_service.semantic_search(request.query, request.top_k, request.document_id)
    return SearchResponse(mode="semantic", query=request.query, results=results)


@router.post("/search/hybrid", response_model=SearchResponse)
async def hybrid_search(request: SearchRequest) -> SearchResponse:
    results = kb_service.hybrid_search(request.query, request.top_k, request.document_id)
    return SearchResponse(mode="hybrid", query=request.query, results=results)


@router.post("/qa", response_model=AnswerResponse)
async def qa(request: AnswerRequest) -> AnswerResponse:
    result = kb_service.answer(
        request.query,
        request.top_k,
        request.document_id,
        request.temporary_document_ids,
        request.session_id,
    )
    return AnswerResponse(**result)
