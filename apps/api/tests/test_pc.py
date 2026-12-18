from types import SimpleNamespace
from typing import Any

import pytest
from api.pc import solver
from api.routers.api.v1 import solve as solve_module
from db.accessors.pc_access_code import activate, generate, is_usable
from db.models.pc_access_code import PCAccessCode
from db.models.pc_content import LEVELS
from fastapi.testclient import TestClient

from api.pc.seed import rows
from conftest import build_app


@pytest.fixture
def client() -> TestClient:
    return TestClient(build_app())


def test_student_routes_refuse_a_request_without_an_access_code(client: TestClient) -> None:
    assert client.get("/api/v1/content?level=6e").status_code == 401
    assert client.post("/api/v1/solve/image").status_code == 401


def test_admin_routes_refuse_a_wrong_admin_code(client: TestClient) -> None:
    res = client.get("/api/v1/admin/codes", headers={"x-admin-code": "wrong"})
    assert res.status_code == 401


class FakeMessages:
    @staticmethod
    def _content(response_text: str) -> SimpleNamespace:
        return SimpleNamespace(choices=[SimpleNamespace(message=SimpleNamespace(content=response_text))])


class FakeChat:
    def __init__(self, reply: str) -> None:
        self.reply = reply
        self.calls: list[dict[str, Any]] = []

    async def complete_async(self, **kwargs: Any) -> SimpleNamespace:
        self.calls.append(kwargs)
        return SimpleNamespace(choices=[SimpleNamespace(message=SimpleNamespace(content=self.reply))])


class FakeOcr:
    def __init__(self, markdown: str) -> None:
        self.markdown = markdown
        self.calls: list[dict[str, Any]] = []

    async def process_async(self, **kwargs: Any) -> SimpleNamespace:
        self.calls.append(kwargs)
        return SimpleNamespace(pages=[SimpleNamespace(markdown=self.markdown)])


class FakeClient:
    def __init__(self, reply: str = "RÉPONSE : 42", markdown: str = "Un train roule à 90 km/h.") -> None:
        self.chat = FakeChat(reply)
        self.ocr = FakeOcr(markdown)


async def test_solve_image_sends_a_data_uri_and_returns_the_text() -> None:
    client = FakeClient(reply="ÉNONCÉ : ...\nRÉPONSE : 19,6 m")
    resolution = await solver.solve_image(client, b"jpeg-bytes", "image/jpeg")

    assert resolution.endswith("19,6 m")
    call = client.chat.calls[0]
    user_content = call["messages"][1]["content"]
    assert user_content[0]["image_url"].startswith("data:image/jpeg;base64,")


async def test_solve_pdf_extracts_then_solves() -> None:
    client = FakeClient()
    resolution = await solver.solve_pdf(client, b"pdf-bytes")

    assert client.ocr.calls[0]["document"]["document_url"].startswith("data:application/pdf;base64,")
    assert client.chat.calls[0]["messages"][1]["content"] == "Un train roule à 90 km/h."
    assert resolution == "RÉPONSE : 42"


async def test_solve_pdf_on_an_ocr_void_answers_that_it_cannot_read() -> None:
    client = FakeClient(markdown="  ")
    resolution = await solver.solve_pdf(client, b"pdf-bytes")

    assert "illisible" in resolution
    assert client.chat.calls == []


def test_generated_codes_have_the_readable_shape() -> None:
    code = generate()
    assert code.startswith("PCT-")
    assert len(code) == len("PCT-XXXX-XXXX")
    assert "0" not in code and "1" not in code and "O" not in code and "I" not in code


def test_a_dormant_code_activates_once_and_expires_after_its_duration() -> None:
    dormant = PCAccessCode(code="PCT-TEST-TEST", duration_days=30)
    assert is_usable(dormant)

    activate(dormant)
    assert dormant.activated_at is not None and dormant.expires_at is not None
    assert is_usable(dormant)

    activated_at, expires_at = dormant.activated_at, dormant.expires_at
    activate(dormant)
    assert dormant.activated_at == activated_at and dormant.expires_at == expires_at

    revoked = PCAccessCode(code="PCT-REVOKED", duration_days=30, revoked=True)
    assert not is_usable(revoked)


def test_the_seed_covers_every_level_with_corrected_exercises() -> None:
    seeded = rows()
    levels = {row.level for row in seeded}
    assert set(LEVELS) <= levels

    for row in seeded:
        assert row.kind in ("fiche", "exercise")
        if row.kind == "exercise":
            assert (row.answer or "").strip(), f"an exercise without correction: {row.title}"


def test_the_solve_route_refuses_an_unsupported_image_type(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    from api.routers.api.v1._access import require_access

    app = build_app()
    app.dependency_overrides[require_access] = lambda: "PCT-OK-OK01"
    client = TestClient(app)
    fake = FakeClient()
    monkeypatch.setattr(solve_module, "mistral_client", lambda: fake)
    res = client.post(
        "/api/v1/solve/image",
        files={"image": ("photo.gif", b"gif-bytes", "image/gif")},
        headers={"x-access-code": "PCT-OK-OK01"},
    )
    assert res.status_code == 415
    assert fake.chat.calls == []
