"""Asynchronous API client functions for the example feature."""

import httpx

from app_types.api import ApiResponse
from features.example.schemas.example_schema import ExampleCreateSchema, ExampleItemSchema
from lib.http_client import create_http_client


async def fetch_examples_api() -> ApiResponse[list[ExampleItemSchema]]:
    """Fetch example items asynchronously using `httpx.AsyncClient`."""
    try:
        async with create_http_client(timeout=2.0) as client:
            response = await client.get("/examples")
            response.raise_for_status()
            payload = response.json()
            items = [ExampleItemSchema.model_validate(raw) for raw in payload]
            return ApiResponse(success=True, data=items, status_code=response.status_code)
    except (httpx.HTTPStatusError, httpx.RequestError) as exc:
        return ApiResponse(success=False, message=str(exc), status_code=503)


async def create_example_api(payload: ExampleCreateSchema) -> ApiResponse[ExampleItemSchema]:
    """Create an example item via async HTTP POST."""
    try:
        async with create_http_client(timeout=2.0) as client:
            response = await client.post("/examples", json=payload.model_dump())
            response.raise_for_status()
            item = ExampleItemSchema.model_validate(response.json())
            return ApiResponse(success=True, data=item, status_code=response.status_code)
    except (httpx.HTTPStatusError, httpx.RequestError) as exc:
        return ApiResponse(success=False, message=str(exc), status_code=503)
