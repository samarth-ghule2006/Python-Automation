########################################################
# Testing Using Patch
########################################################

from unittest.mock import patch

from model_service import GenerateReply


def test_model_response():

    with patch(
        "model_service.CallModel",
        return_value="  Hello Samarth  "
    ) as MockModel:

        Result = GenerateReply("Hello")

        assert Result == "Hello Samarth"

        MockModel.assert_called_once_with("Hello")


def test_model_timeout():

    with patch(
        "model_service.CallModel",
        side_effect=TimeoutError
    ) as MockModel:

        Result = GenerateReply("Hello")

        assert Result == "Model unavailable"

        MockModel.assert_called_once_with("Hello")