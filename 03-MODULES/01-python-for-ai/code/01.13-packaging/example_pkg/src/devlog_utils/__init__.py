"""devlog_utils: count log levels and failure reasons in MDM-style device logs.

The package's public API is what this file re-exports. Callers write
`from devlog_utils import summarize`, not `from devlog_utils.summary import summarize`,
so you can reorganize internal modules later without breaking them.
"""

from devlog_utils.summary import LogSummary, summarize

__all__ = ["LogSummary", "summarize"]
__version__ = "0.1.0"
