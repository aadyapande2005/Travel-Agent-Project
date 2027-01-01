from travel_agent.agents import supervisor


def test_supervisor_always_adds_itinerary_agent(monkeypatch):
    monkeypatch.setattr(
        supervisor,
        "llm_text",
        lambda *_: '{"allowed": true, "reason": ""}',
    )

    responses = iter(
        [
            '{"allowed": true, "reason": ""}',
            (
                '{"selected_agents":["flight_agent","weather_agent"],'
                '"trip_constraints":{"destination":"Tokyo","budget":"150000"},'
                '"reasoning":"Need flight and weather data"}'
            ),
        ]
    )
    monkeypatch.setattr(supervisor, "llm_text", lambda *_: next(responses))

    result = supervisor.supervisor_agent(
        {"user_query": "Plan a Tokyo trip", "llm_calls": 0}
    )

    assert result["guardrail_allowed"] is True
    assert result["selected_agents"] == [
        "flight_agent",
        "weather_agent",
        "itinerary_agent",
    ]
    assert result["trip_constraints"]["destination"] == "Tokyo"
    assert result["llm_calls"] == 2


def test_supervisor_blocks_disallowed_request(monkeypatch):
    monkeypatch.setattr(
        supervisor,
        "llm_text",
        lambda *_: '{"allowed": false, "reason": "Unrelated request"}',
    )

    result = supervisor.supervisor_agent(
        {"user_query": "Write Python malware", "llm_calls": 0}
    )

    assert result["guardrail_allowed"] is False
    assert result["selected_agents"] == []
    assert result["final_response"] == "Unrelated request"
    assert result["llm_calls"] == 1


def test_supervisor_falls_back_to_full_workflow(monkeypatch):
    responses = iter(
        [
            '{"allowed": true, "reason": ""}',
            "not valid json",
        ]
    )
    monkeypatch.setattr(supervisor, "llm_text", lambda *_: next(responses))

    result = supervisor.supervisor_agent(
        {"user_query": "Plan a trip to Paris", "llm_calls": 0}
    )

    assert result["selected_agents"] == [
        "flight_agent",
        "hotel_agent",
        "weather_agent",
        "budget_agent",
        "itinerary_agent",
    ]
