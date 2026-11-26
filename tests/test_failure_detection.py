import pandas as pd


def test_invalid_price_detection():
    df = pd.DataFrame({
        "product_price": [25.0, -10.0, 50.0]
    })

    invalid_prices = df[df["product_price"] <= 0]

    assert len(invalid_prices) == 1
    assert invalid_prices.iloc[0]["product_price"] == -10.0