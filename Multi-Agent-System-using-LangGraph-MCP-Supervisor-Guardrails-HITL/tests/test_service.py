from types import SimpleNamespace

from travel_agent import service


def test_resume_requires_thread_id():
    try:
        service.resume_travel_agent("", approved=True)
    except ValueError as exc:
        assert "thread_id is required" in str(exc)
    else:
        raise AssertionError("Expected ValueError")


def test_serialize_result_uses_interrupt_for_pending_approval():
    result = {
        "__interrupt__": [
            SimpleNamespace(
                value={
                    "draft_itinerary": "Day 1: Arrive",
                    "approval_request": "Please approve",
                }
            )
        ],
        "selected_agents": ["itinerary_agent"],
    }

    serialized = service._serialize_result(result, "thread-123")

    assert serialized["thread_id"] == "thread-123"
    assert serialized["answer"] == "Day 1: Arrive"
    assert serialized["itinerary"] == "Day 1: Arrive"
    assert serialized["requires_approval"] is True
    assert serialized["approval_request"] == "Please approve"
