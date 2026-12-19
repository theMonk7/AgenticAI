from datetime import datetime

import stdlib_tools as st
from stdlib_tools import Capability, DeviceEvent, ErrorStormDetector, Severity


def test_cache_avoids_repeat_work_and_reports_hits() -> None:
    st.fake_embed.cache_clear()
    before = st.REAL_CALLS
    texts = ["enrollment failed", "cert expired", "enrollment failed", "enrollment failed"]
    vectors = [st.fake_embed(t) for t in texts]
    assert st.REAL_CALLS - before == 2  # only two distinct texts were computed
    assert vectors[0] is vectors[2]  # the same cached tuple object is returned
    info = st.fake_embed.cache_info()
    assert (info.hits, info.misses) == (2, 2)
    assert st.cache_hit_rate() == 0.5


def test_strenum_and_intflag() -> None:
    assert Severity.ERROR == "error"  # a StrEnum member IS a str
    assert Severity("warning") is Severity.WARNING
    perms = Capability.READ | Capability.WRITE
    assert Capability.WRITE in perms
    assert Capability.DELETE not in perms


def test_partial_presets_keyword() -> None:
    assert st.critical_alert("IPAD-0042", "disk full") == "[CRITICAL] IPAD-0042: disk full"


def test_singledispatch_picks_by_type() -> None:
    when = datetime(2026, 12, 1, 9, 30, 15, 123456)
    assert st.to_text(when) == "2026-12-01T09:30:15"
    assert st.to_text([Severity.ERROR, 3]) == "ERROR, 3"
    assert st.to_text(42) == "42"


EVENTS = [
    DeviceEvent("IPAD-1", Severity.ERROR, "cert_expired"),
    DeviceEvent("IPAD-1", Severity.INFO, "checkin"),
    DeviceEvent("MAC-7", Severity.WARNING, "low_disk"),
    DeviceEvent("IPAD-1", Severity.CRITICAL, "cert_expired"),
    DeviceEvent("WIN-3", Severity.INFO, "checkin"),
]


def test_counter_and_defaultdict_aggregation() -> None:
    assert st.problems_per_device(EVENTS) == {"IPAD-1": 2, "MAC-7": 1}
    # "cert_expired" and "checkin" tie at 2; compare as a sorted list so the test does not depend on tie order
    assert sorted(st.top_reasons(EVENTS, 2)) == [("cert_expired", 2), ("checkin", 2)]
    groups = st.group_by_device(EVENTS)
    assert sorted(groups) == ["IPAD-1", "MAC-7", "WIN-3"]
    assert len(groups["IPAD-1"]) == 3


def test_rolling_window_detects_storm_and_forgets_old_events() -> None:
    detector = ErrorStormDetector(size=3, threshold=2)
    error = DeviceEvent("X", Severity.ERROR, "boom")
    ok = DeviceEvent("X", Severity.INFO, "fine")
    assert detector.add(error) is False
    assert detector.add(error) is True
    detector.add(ok)
    detector.add(ok)  # window is now [error, ok, ok]
    assert detector.add(ok) is False  # [ok, ok, ok]: the errors fell out of the window
    assert len(detector.window) == 3


def test_chainmap_layers() -> None:
    config = st.layered_config(cli={"timeout": 5}, env={"timeout": 30, "region": "eu"}, defaults={"timeout": 60, "retries": 3})
    assert config["timeout"] == 5
    assert config["region"] == "eu"
    assert config["retries"] == 3
