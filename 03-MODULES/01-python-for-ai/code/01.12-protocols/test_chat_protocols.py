import pytest

from chat_protocols import (
    ChatModel,
    Cost,
    EchoModel,
    HalfStore,
    Impostor,
    KeywordStore,
    KeywordTriageModel,
    PromptTemplate,
    triage,
)


def test_both_fakes_satisfy_the_protocol_without_inheriting() -> None:
    for model in (EchoModel(), KeywordTriageModel()):
        assert isinstance(model, ChatModel)
        assert ChatModel not in type(model).__mro__  # structural, not nominal


def test_triage_accepts_any_chat_model() -> None:
    assert triage(KeywordTriageModel(), "VPN drops after password reset") == "access"
    assert triage(KeywordTriageModel(), "Laptop battery swelling") == "hardware"
    assert "classify this it ticket" in triage(EchoModel(), "printer offline")


def test_runtime_checkable_only_checks_names_not_signatures() -> None:
    # isinstance() passes even though Impostor.complete has the wrong signature.
    # Only a static type checker (ty) catches this: don't rely on isinstance for safety.
    assert isinstance(Impostor(), ChatModel)


def test_abc_refuses_incomplete_subclass() -> None:
    with pytest.raises(TypeError):
        HalfStore()  # type: ignore[abstract]


def test_abc_shares_behaviour() -> None:
    store = KeywordStore()
    assert store.add_many({"kb1": "reset vpn profile", "kb2": "replace battery", "kb3": "vpn certificate expired"}) == 3
    assert store.search("vpn expired", k=2) == ["kb3", "kb1"]


def test_cost_value_type() -> None:
    a = Cost.from_tokens(1_500, usd_per_million=0.40)  # 0.0006
    b = Cost(0.0004)
    assert a + b == Cost(0.001)
    assert sum([a, b]) == Cost(0.001)  # uses __radd__ with the starting 0
    assert b < a and a >= b  # >= comes from total_ordering
    assert repr(Cost(0.5)) == "Cost(usd=0.500000)"
    assert len({Cost(0.1), Cost(0.1)}) == 1  # hashable, equal values collapse in a set


def test_prompt_template_is_callable() -> None:
    summarize = PromptTemplate("Summarize the log for {device} in one sentence.")
    assert summarize(device="IPAD-0042") == "Summarize the log for IPAD-0042 in one sentence."
