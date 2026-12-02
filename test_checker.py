
from checker import check_answer

reference = """
Customers can return products within 30 days.
Products must be unused and have the original receipt.
Refunds are issued to the original payment method.
"""


def test_supported_claim():
    answer = "Customers can return products within 30 days."

    results = check_answer(reference, answer)

    assert results[0]["verdict"] == "supported"


def test_unsupported_claim():
    answer = "Customers receive free products with every return."

    results = check_answer(reference, answer)

    assert results[0]["verdict"] == "unsupported"


def test_partially_supported_claim():
    answer = """
    Customers can return products within 30 days
    and receive a full refund.
    """

    results = check_answer(reference, answer)

    assert results[0]["verdict"] == "partially_supported"
