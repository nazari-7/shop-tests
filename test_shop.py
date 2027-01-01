import pytest
from shop import Shop

from test_data import ORDER, PRICE, EXTRA_PRICE, MIN_PRICE, INVALID_PRICES


@pytest.fixture
def shop():
    s = Shop()
    s.add(PRICE)
    return s


def test_total_matches_cart(shop):
    shop.add(EXTRA_PRICE)
    shop.add(MIN_PRICE)
    for bad in INVALID_PRICES:
        with pytest.raises(ValueError):
            shop.add(bad)
    assert shop.total() == PRICE + EXTRA_PRICE + MIN_PRICE


def test_retry_charges_once(shop):
    shop.pay(ORDER)
    shop.pay(ORDER)
    assert shop.charges == [(ORDER, PRICE)]


def test_failed_payment_gives_no_course(shop):
    assert shop.pay(ORDER, success=False) is False
    shop.deliver(ORDER)
    assert shop.delivered == []


def test_full_purchase(shop):
    assert shop.pay(ORDER) is True
    shop.deliver(ORDER)
    shop.deliver(ORDER)
    assert shop.charges == [(ORDER, PRICE)]
    assert shop.delivered == [ORDER]
