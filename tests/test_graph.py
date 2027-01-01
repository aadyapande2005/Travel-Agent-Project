from travel_agent.graph import route_after_agent, route_from_supervisor


def test_route_from_supervisor_uses_guardrail_before_agents():
    state = {
        "guardrail_allowed": False,
        "selected_agents": ["flight_agent", "itinerary_agent"],
    }

    assert route_from_supervisor(state) == "guardrail_blocked"


def test_route_from_supervisor_uses_first_selected_agent():
    state = {
        "guardrail_allowed": True,
        "selected_agents": ["itinerary_agent", "weather_agent"],
    }

    assert route_from_supervisor(state) == "weather_agent"


def test_route_from_supervisor_falls_back_to_itinerary():
    assert route_from_supervisor({"guardrail_allowed": True, "selected_agents": []}) == (
        "itinerary_agent"
    )


def test_route_after_agent_skips_unselected_agents():
    route = route_after_agent("hotel_agent")
    state = {"selected_agents": ["hotel_agent", "itinerary_agent"]}

    assert route(state) == "itinerary_agent"


def test_route_after_agent_uses_agent_order():
    route = route_after_agent("flight_agent")
    state = {
        "selected_agents": [
            "flight_agent",
            "weather_agent",
            "itinerary_agent",
        ]
    }

    assert route(state) == "weather_agent"
