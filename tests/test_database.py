from travel_agent.database import get_database_url


def test_local_database_url_does_not_require_ssl(monkeypatch):
    monkeypatch.setenv(
        "DATABASE_URL",
        "postgresql://user:password@localhost:5432/travel",
    )

    assert get_database_url() == (
        "postgresql://user:password@localhost:5432/travel"
    )


def test_remote_database_url_requires_ssl(monkeypatch):
    monkeypatch.setenv(
        "DATABASE_URL",
        "postgresql://user:password@example.com:5432/travel",
    )

    assert get_database_url().endswith("sslmode=require")


def test_missing_database_url_is_reported(monkeypatch):
    monkeypatch.delenv("DATABASE_URL", raising=False)

    try:
        get_database_url()
    except ValueError as exc:
        assert "DATABASE_URL is missing" in str(exc)
    else:
        raise AssertionError("Expected ValueError")
