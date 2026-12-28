########################################################
# Monkeypatching in Pytest
########################################################

import model_service


def test_replace_function(monkeypatch):

    def FakeModel(Prompt):

        return "  Mocked AI response  "

    monkeypatch.setattr(
        model_service,
        "CallModel",
        FakeModel
    )

    Result = model_service.GenerateReply("Hello")

    assert Result == "Mocked AI response"


def test_environment_variable(monkeypatch):

    monkeypatch.setenv("APP_MODEL", "test_model")

    assert model_service.GetModelName() == "test_model"


def test_default_environment(monkeypatch):

    monkeypatch.delenv("APP_MODEL", raising=False)

    assert model_service.GetModelName() == "default_model"