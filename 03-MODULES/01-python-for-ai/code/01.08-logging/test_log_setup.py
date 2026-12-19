import io
import json
import logging

from log_setup import configure_logging, redact, run_id_var


def make_logger(name: str, level: str = "DEBUG", json_format: bool = True) -> tuple[logging.Logger, io.StringIO]:
    stream = io.StringIO()
    configure_logging(level, json_format=json_format, stream=stream, logger_name=name)
    return logging.getLogger(name), stream


def lines(stream: io.StringIO) -> list[dict[str, object]]:
    return [json.loads(line) for line in stream.getvalue().splitlines()]


def test_json_line_has_core_fields_and_extras() -> None:
    log, stream = make_logger("t.core")
    log.info("synced %d devices", 42, extra={"device_group": "finance", "duration_ms": 812})
    [entry] = lines(stream)
    assert entry["level"] == "INFO"
    assert entry["logger"] == "t.core"
    assert entry["msg"] == "synced 42 devices"
    assert entry["device_group"] == "finance" and entry["duration_ms"] == 812
    assert str(entry["ts"]).endswith("+00:00")  # timestamps are UTC


def test_redacts_keys_and_emails_in_message_args() -> None:
    log, stream = make_logger("t.redact")
    log.warning("retrying with key %s for %s", "sk-proj-abcdefghijklmnop1234", "ana.lopez@example.com")
    [entry] = lines(stream)
    assert "sk-proj" not in stream.getvalue()
    assert "example.com" not in stream.getvalue()
    assert entry["msg"] == "retrying with key [REDACTED_KEY] for [REDACTED_EMAIL]"


def test_redacts_string_extra_fields() -> None:
    log, stream = make_logger("t.extra")
    log.info("request sent", extra={"auth_header": "Bearer abcdef1234567890"})
    [entry] = lines(stream)
    assert entry["auth_header"] == "Bearer [REDACTED]"


def test_run_id_comes_from_contextvar() -> None:
    log, stream = make_logger("t.run")
    token = run_id_var.set("run-42")
    try:
        log.info("step done")
    finally:
        run_id_var.reset(token)
    log.info("outside any run")
    first, second = lines(stream)
    assert first["run_id"] == "run-42"
    assert second["run_id"] is None


def test_exception_is_included_and_redacted() -> None:
    log, stream = make_logger("t.exc")
    try:
        raise ValueError("bad key sk-abcdefghijklmnopqrstuv")
    except ValueError:
        log.exception("provider call failed")
    [entry] = lines(stream)
    assert "ValueError" in str(entry["exc"])
    assert "sk-abcdef" not in str(entry["exc"])


def test_level_filtering_drops_lower_levels() -> None:
    log, stream = make_logger("t.level", level="WARNING")
    log.info("too chatty")
    log.warning("worth knowing")
    assert [e["msg"] for e in lines(stream)] == ["worth knowing"]


def test_configuring_twice_does_not_duplicate_lines() -> None:
    log, _ = make_logger("t.twice")
    log, stream = make_logger("t.twice")
    log.info("once")
    assert len(stream.getvalue().splitlines()) == 1


def test_text_format_for_development() -> None:
    log, stream = make_logger("t.text", json_format=False)
    log.info("hello %s", "bob@example.org")
    out = stream.getvalue()
    assert "INFO" in out and "[REDACTED_EMAIL]" in out


def test_redact_leaves_normal_text_alone() -> None:
    assert redact("device dev-001 is compliant") == "device dev-001 is compliant"
