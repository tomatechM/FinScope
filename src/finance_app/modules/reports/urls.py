"""URL builders for the Reports feature."""

from collections.abc import Mapping
from typing import Any
from urllib.parse import urlencode

from flask import url_for

from finance_app.core.urls import QueryStringArgs, build_query_url, clean_query


def build_reports_url(
    endpoint: str = "reports.overview",
    route_values: Mapping[str, Any] | None = None,
    **params: object,
) -> str:
    """Build a Reports URL with optional route values and blank query values removed."""
    route = url_for(endpoint, **dict(route_values or {}))
    cleaned_params = clean_query(params)
    query = urlencode(cleaned_params, doseq=True)
    return f"{route}?{query}" if query else route


def reports_url(
    args: QueryStringArgs,
    endpoint: str = "reports.overview",
    route_values: dict[str, Any] | None = None,
    **overrides: object,
) -> str:
    """Build a Reports URL that preserves current query parameters."""
    return build_query_url(args, endpoint, route_values, **overrides)
