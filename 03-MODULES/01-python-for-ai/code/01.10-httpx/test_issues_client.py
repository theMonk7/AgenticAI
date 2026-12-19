"""Offline tests for issues_client.py: httpx.MockTransport answers instead of GitHub.

Run: uv run pytest 03-MODULES/01-python-for-ai/code/01.10-httpx -v
"""

from collections.abc import Callable
from datetime import UTC, datetime

import httpx
import pytest

from issues_client import IssuesClient, NotFound, ProviderUnavailable, RateLimited


def issue(number: int, *, pr: bool = False) -> dict[str, object]:
    data: dict[str, object] = {
        "number": number,
        "title": f"Enrollment fails on device batch {number}",
        "state": "open",
        "html_url": f"https://github.com/acme/mdm/issues/{number}",
        "comments": 1,
        "user": {"login": "alice"},
        "labels": [{"name": "bug"}],
        "extra_field_we_ignore": True,
    }
    if pr:
        data["pull_request"] = {"url": "https://api.github.com/repos/acme/mdm/pulls/3"}
    return data


def make_client(handler: Callable[[httpx.Request], httpx.Response]) -> IssuesClient:
    return IssuesClient(transport=httpx.MockTransport(handler))


def test_follows_link_header_across_two_pages() -> None:
    seen: list[httpx.Request] = []

    def handler(request: httpx.Request) -> httpx.Response:
        seen.append(request)
        if request.url.params.get("page") == "2":
            return httpx.Response(200, json=[issue(3, pr=True)])
        next_url = "https://api.github.com/repos/acme/mdm/issues?state=open&per_page=2&page=2"
        return httpx.Response(200, json=[issue(1), issue(2)], headers={"Link": f'<{next_url}>; rel="next"'})

    with make_client(handler) as client:
        issues = list(client.iter_issues("acme", "mdm", per_page=2))

    assert [i.number for i in issues] == [1, 2, 3]
    assert issues[2].is_pull_request and not issues[0].is_pull_request
    assert len(seen) == 2
    assert seen[0].url.params["per_page"] == "2"
    assert seen[0].headers["User-Agent"].startswith("agentic-course")


def test_404_becomes_not_found() -> None:
    with make_client(lambda request: httpx.Response(404, json={"message": "Not Found"})) as client:
        with pytest.raises(NotFound):
            list(client.iter_issues("acme", "does-not-exist"))


def test_403_with_exhausted_limit_becomes_rate_limited() -> None:
    reset = 1_798_761_600

    def handler(request: httpx.Request) -> httpx.Response:
        return httpx.Response(
            403,
            json={"message": "API rate limit exceeded"},
            headers={"x-ratelimit-remaining": "0", "x-ratelimit-reset": str(reset)},
        )

    with make_client(handler) as client:
        with pytest.raises(RateLimited) as info:
            list(client.iter_issues("acme", "mdm"))
    assert info.value.reset_at == datetime.fromtimestamp(reset, tz=UTC)


def test_timeout_becomes_provider_unavailable() -> None:
    def handler(request: httpx.Request) -> httpx.Response:
        raise httpx.ReadTimeout("simulated slow server", request=request)

    with make_client(handler) as client:
        with pytest.raises(ProviderUnavailable) as info:
            list(client.iter_issues("acme", "mdm"))
    assert isinstance(info.value.__cause__, httpx.ReadTimeout)  # original error kept via `raise ... from`


def test_token_is_sent_as_bearer_header() -> None:
    captured: dict[str, str] = {}

    def handler(request: httpx.Request) -> httpx.Response:
        captured["auth"] = request.headers.get("Authorization", "")
        return httpx.Response(200, json=[])

    with IssuesClient("fake-token-for-test", transport=httpx.MockTransport(handler)) as client:
        assert list(client.iter_issues("acme", "mdm")) == []
    assert captured["auth"] == "Bearer fake-token-for-test"
