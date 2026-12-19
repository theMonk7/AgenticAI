# example_pkg is a separate project with its own environment. Its tests import devlog_utils,
# which is NOT installed in the course workspace, so skip it when pytest runs from the repo root.
# Run those tests from inside example_pkg instead:  cd example_pkg && uv run pytest
collect_ignore = ["example_pkg"]
