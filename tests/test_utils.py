import pytest

from travel_agent.utils import json_from_llm


def test_json_from_llm_extracts_embedded_object():
    assert json_from_llm('Prefix {"allowed": true} suffix') == {"allowed": True}


@pytest.mark.parametrize("text", ["", "no json", "[]"])
def test_json_from_llm_rejects_missing_object(text):
    with pytest.raises(ValueError):
        json_from_llm(text)
