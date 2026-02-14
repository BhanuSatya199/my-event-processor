import pytest
from consumer_service.src.consumer_logic import process_order



def test_process_order_success(mocker):
    mock_db = mocker.Mock()
    order = {"order_id": "123", "amount": 100}

    result = process_order(order, mock_db)

    assert result is True
    mock_db.save.assert_called_once_with(order)


def test_process_order_failure(mocker):
    mock_db = mocker.Mock()
    mock_db.save.side_effect = Exception("DB error")

    order = {"order_id": "123", "amount": 100}

    with pytest.raises(Exception):
        process_order(order, mock_db)
