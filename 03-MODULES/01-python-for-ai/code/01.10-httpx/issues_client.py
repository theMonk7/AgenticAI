"""01.10 · A typed GitHub issues client built on httpx.

Shows the pattern every provider SDK uses underneath: one long-lived httpx.Client,
explicit timeouts, HTTP errors mapped to your own exception types, pagination,
and Pydantic models at the boundary.

Run against the real API (unauthenticated: low hourly limit; set GITHUB_TOKEN in .env to raise it):
    uv run python 03-MODULES/01-python-for-ai/code/01.10-httpx/issues_client.py astral-sh uv
"""

import logging
import os
import sys
from collections.abc import Iterator
from datetime import UTC, datetime
from typing import Any, Literal, Self

import httpx
from pydantic import BaseModel, Field, ValidationError

log = logging.getLogger(__name__)


# ---------- your own error vocabulary (callers never see raw httpx errors) ----------


class GitHubError(Exception):
    """Base class: catch this to handle any failure from this client."""


class NotFound(GitHubError):
    """The repository or resource does not exist (or is private and we have no access)."""


class RateLimited(GitHubError):
    """The API refused the request because the rate limit is used up."""

    def __init__(self, reset_at: datetime | None) -> None:
        self.reset_at = reset_at
        when = reset_at.isoformat() if reset_at else "unknown time"
        super().__init__(f"GitHub rate limit exhausted; resets at {when}")


class ProviderUnavailable(GitHubError):
    """Network failure or timeout: the request may be worth retrying later."""


class BadResponse(GitHubError):
    """The API answered, but not with data in the shape we expect."""


# ---------- data contracts for what we read ----------


class User(BaseModel):
    login: str


class Label(BaseModel):
    name: str


class Issue(BaseModel):
    number: int
    title: str
    state: Literal["open", "closed"]
    html_url: str
    comments: int = 0
    user: User
    labels: list[Label] = Field(default_factory=list)
    # The issues endpoint also returns pull requests; they carry this extra key.
    pull_request: dict[str, Any] | None = None

    @property
    def is_pull_request(self) -> bool:
        return self.pull_request is not None


# ---------- the client ----------


class IssuesClient:
    def __init__(
        self,
        token: str | None = None,
        *,
        base_url: str = "https://api.github.com",
        timeout_seconds: float = 10.0,
        transport: httpx.BaseTransport | None = None,  # tests pass httpx.MockTransport here
    ) -> None:
        headers = {
            "Accept": "application/vnd.github+json",
            "User-Agent": "agentic-course-01.10",  # GitHub rejects requests without a User-Agent
        }
        if token:
            headers["Authorization"] = f"Bearer {token}"
        self._client = httpx.Client(
            base_url=base_url,
            headers=headers,
            timeout=httpx.Timeout(timeout_seconds, connect=5.0),
            transport=transport,
            event_hooks={"response": [self._log_response]},
        )

    # context-manager support so the connection pool is always closed
    def __enter__(self) -> Self:
        return self

    def __exit__(self, *exc_info: object) -> None:
        self.close()

    def close(self) -> None:
        self._client.close()

    @staticmethod
    def _log_response(response: httpx.Response) -> None:
        # Never log headers wholesale: the request carries the Authorization token.
        log.info(
            "github response",
            extra={"method": response.request.method, "url": str(response.request.url), "status": response.status_code},
        )

    def _get(self, url: str, params: dict[str, str | int] | None = None) -> httpx.Response:
        try:
            response = self._client.get(url, params=params)
        except httpx.TimeoutException as exc:
            raise ProviderUnavailable(f"timed out calling {url}") from exc
        except httpx.RequestError as exc:  # DNS, connection refused, TLS problems...
            raise ProviderUnavailable(f"network error calling {url}: {exc}") from exc

        if response.status_code == 404:
            raise NotFound(f"not found: {url}")
        if response.status_code in (403, 429) and response.headers.get("x-ratelimit-remaining") == "0":
            reset = response.headers.get("x-ratelimit-reset")
            reset_at = datetime.fromtimestamp(int(reset), tz=UTC) if reset and reset.isdigit() else None
            raise RateLimited(reset_at)
        try:
            response.raise_for_status()
        except httpx.HTTPStatusError as exc:
            raise GitHubError(f"GitHub returned HTTP {exc.response.status_code} for {url}") from exc
        return response

    def iter_issues(
        self,
        owner: str,
        repo: str,
        *,
        state: Literal["open", "closed", "all"] = "open",
        per_page: int = 30,
        max_pages: int = 5,
    ) -> Iterator[Issue]:
        """Yield issues page by page, following the Link header until there is no next page."""
        url: str | None = f"/repos/{owner}/{repo}/issues"
        params: dict[str, str | int] | None = {"state": state, "per_page": per_page}
        pages = 0
        while url is not None and pages < max_pages:
            response = self._get(url, params=params)
            pages += 1
            payload = response.json()
            if not isinstance(payload, list):
                raise BadResponse(f"expected a list of issues, got {type(payload).__name__}")
            for raw in payload:
                try:
                    yield Issue.model_validate(raw)
                except ValidationError as exc:
                    raise BadResponse(f"unexpected issue shape: {exc.error_count()} validation errors") from exc
            # httpx parses the Link header for us; the next URL already contains the query string.
            url = response.links.get("next", {}).get("url")
            params = None


def main(argv: list[str]) -> int:
    from dotenv import load_dotenv

    logging.basicConfig(level=logging.INFO, format="%(levelname)s %(name)s %(message)s")
    load_dotenv()
    owner, repo = (argv + ["astral-sh", "uv"])[:2]
    try:
        with IssuesClient(os.getenv("GITHUB_TOKEN")) as client:
            for i, issue in enumerate(client.iter_issues(owner, repo, per_page=10, max_pages=1)):
                kind = "PR   " if issue.is_pull_request else "issue"
                print(f"{kind} #{issue.number:<6} {issue.title[:70]}")
                if i >= 9:
                    break
    except RateLimited as exc:
        print(f"Rate limited until {exc.reset_at}. Add GITHUB_TOKEN to .env or wait.")
        return 1
    except GitHubError as exc:
        print(f"Failed: {exc}")
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
