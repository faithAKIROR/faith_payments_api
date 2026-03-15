from unittest.mock import MagicMock
import pytest
from app.services.payment_service import PaymentService, STATUS


def test_capture_sets_status_to_succeeded():
    stub_repo = MagicMock()
    stub_repo.find_payment_by_id.return_value = {"id":"pay_1","amount":1000,"status":"pending"}
    stub_repo.save_payment.side_effect = lambda p: p

    service = PaymentService(stub_repo)
    result = service.capture("pay_1")
    assert result["status"] == STATUS["SUCCEEDED"]


def test_fail_logs_warning():
    logger = MagicMock()
    stub_repo = MagicMock()
    stub_repo.find_payment_by_id.return_value = {"id":"pay_1","amount":1000,"status":"pending"}
    stub_repo.save_payment.side_effect = lambda p: p

    service = PaymentService(stub_repo, logger)
    service.fail("pay_1")
    logger.warn.assert_called()