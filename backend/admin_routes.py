from __future__ import annotations

import logging
from typing import Any

from fastapi import APIRouter, Depends, HTTPException, Query, Response

from backend.admin_auth import (
    AdminSession,
    clear_session_cookie,
    create_session_token,
    get_admin_auth_settings,
    require_admin_session,
    set_session_cookie,
    verify_password,
)
from engine.catalog_repository import (
    create_product,
    get_product,
    list_product_options,
    list_products,
    update_product,
    update_product_status,
)
from engine.runtime_state import refresh_engine_index
from engine.text_retrieval import DEFAULT_RETRIEVAL_MODE

from .schemas import (
    AdminLoginRequest,
    AdminSessionResponse,
    ProductCreate,
    ProductListResponse,
    ProductMutationResponse,
    ProductOptionsResponse,
    ProductResponse,
    ProductStatusUpdate,
    ProductUpdate,
)


logger = logging.getLogger(__name__)

router = APIRouter(prefix="/admin", tags=["admin"])


def payload_to_dict(payload: Any, exclude_unset: bool = True) -> dict[str, Any]:
    return payload.model_dump(exclude_unset=exclude_unset)


def refresh_after_write(should_reindex: bool) -> dict[str, Any] | None:
    if not should_reindex:
        return None

    try:
        return refresh_engine_index(DEFAULT_RETRIEVAL_MODE)
    except Exception as exc:
        logger.exception("Recommendation index refresh failed after product mutation.")
        raise HTTPException(status_code=500, detail="Product was saved, but reindex failed.") from exc


@router.post("/auth/login", response_model=AdminSessionResponse)
def admin_login(payload: AdminLoginRequest, response: Response) -> AdminSessionResponse:
    try:
        settings = get_admin_auth_settings()
    except RuntimeError as exc:
        logger.exception("Admin auth is not configured.")
        raise HTTPException(status_code=500, detail="Admin auth is not configured.") from exc

    email_matches = payload.email.lower() == settings.email
    password_matches = verify_password(payload.password, settings.password_hash)
    if not email_matches or not password_matches:
        raise HTTPException(status_code=401, detail="Invalid admin credentials.")

    token = create_session_token(settings.email, settings)
    set_session_cookie(response, token, settings)
    return AdminSessionResponse(authenticated=True, email=settings.email)


@router.get("/auth/me", response_model=AdminSessionResponse)
def admin_me(session: AdminSession = Depends(require_admin_session)) -> AdminSessionResponse:
    return AdminSessionResponse(authenticated=True, email=session.email)


@router.post("/auth/logout")
def admin_logout(response: Response) -> dict[str, bool]:
    clear_session_cookie(response)
    return {"ok": True}


@router.post("/reindex")
def admin_reindex(_session: AdminSession = Depends(require_admin_session)) -> dict[str, Any]:
    try:
        result = refresh_engine_index(DEFAULT_RETRIEVAL_MODE)
    except Exception as exc:
        logger.exception("Recommendation index refresh failed.")
        raise HTTPException(status_code=500, detail="Recommendation index refresh failed.") from exc
    return {"status": "ok", **result}


@router.get("/products", response_model=ProductListResponse)
def admin_list_products(
    search: str | None = Query(default=None, description="Search by product name or set_id."),
    theme: str | None = Query(default=None),
    category: str | None = Query(default=None),
    is_active: bool | None = Query(default=None),
    limit: int = Query(default=50, ge=1, le=200),
    offset: int = Query(default=0, ge=0),
    _session: AdminSession = Depends(require_admin_session),
) -> ProductListResponse:
    result = list_products(
        search=search,
        theme=theme,
        category=category,
        is_active=is_active,
        limit=limit,
        offset=offset,
    )
    return ProductListResponse(**result)


@router.get("/products/options", response_model=ProductOptionsResponse)
def admin_product_options(_session: AdminSession = Depends(require_admin_session)) -> ProductOptionsResponse:
    return ProductOptionsResponse(**list_product_options())


@router.get("/products/{set_id}", response_model=ProductResponse)
def admin_get_product(
    set_id: str,
    _session: AdminSession = Depends(require_admin_session),
) -> ProductResponse:
    product = get_product(set_id)
    if product is None:
        raise HTTPException(status_code=404, detail="Product not found.")
    return ProductResponse(**product)


@router.post("/products", response_model=ProductMutationResponse, status_code=201)
def admin_create_product(
    payload: ProductCreate,
    reindex: bool = Query(default=True, description="Refresh recommendation indexes after saving."),
    _session: AdminSession = Depends(require_admin_session),
) -> ProductMutationResponse:
    try:
        product = create_product(payload_to_dict(payload))
    except KeyError as exc:
        raise HTTPException(status_code=409, detail=str(exc)) from exc
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc

    reindex_result = refresh_after_write(reindex)
    return ProductMutationResponse(product=ProductResponse(**product), reindex=reindex_result)


@router.put("/products/{set_id}", response_model=ProductMutationResponse)
def admin_update_product(
    set_id: str,
    payload: ProductUpdate,
    reindex: bool = Query(default=True, description="Refresh recommendation indexes after saving."),
    _session: AdminSession = Depends(require_admin_session),
) -> ProductMutationResponse:
    update_payload = payload_to_dict(payload)
    body_set_id = update_payload.pop("set_id", None)
    if body_set_id is not None and body_set_id != set_id:
        raise HTTPException(status_code=400, detail="Body set_id must match the path set_id.")

    product = update_product(set_id, update_payload)
    if product is None:
        raise HTTPException(status_code=404, detail="Product not found.")

    reindex_result = refresh_after_write(reindex) if update_payload else None
    return ProductMutationResponse(product=ProductResponse(**product), reindex=reindex_result)


@router.patch("/products/{set_id}/status", response_model=ProductMutationResponse)
def admin_update_product_status(
    set_id: str,
    payload: ProductStatusUpdate,
    reindex: bool = Query(default=True, description="Refresh recommendation indexes after saving."),
    _session: AdminSession = Depends(require_admin_session),
) -> ProductMutationResponse:
    product = update_product_status(set_id, payload.is_active)
    if product is None:
        raise HTTPException(status_code=404, detail="Product not found.")

    reindex_result = refresh_after_write(reindex)
    return ProductMutationResponse(product=ProductResponse(**product), reindex=reindex_result)
