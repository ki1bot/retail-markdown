import json

from .summaries import build_portfolio


def records(frame):
    return json.loads(
        frame.to_json(
            orient="records",
            date_format="iso",
            double_precision=15
        )
    )


def build_research_payload(namespace):
    inventory = namespace["inventory"]
    sales = namespace["sales"]

    observation_end = namespace["observation_end"]

    snapshot = inventory[
        (inventory["start"] <= observation_end)
        & (inventory["end"] >= observation_end)
    ].copy()

    snapshot = (
        snapshot.sort_values("start")
        .drop_duplicates(
            subset=["sku", "store"],
            keep="last"
        )
    )

    snapshot = snapshot[
        (snapshot["stock"] > 0)
        & (snapshot["price"] > 0)
        & (snapshot["cost"] > 0)
    ].copy()

    snapshot["inventory_value"] = (
        snapshot["stock"] * snapshot["cost"]
    )

    stock_category = (
        snapshot.groupby(
            "category",
            as_index=False
        )
        .agg(
            stock=("stock", "sum"),
            value=("inventory_value", "sum")
        )
        .sort_values(
            "stock",
            ascending=False
        )
    )

    stock_status = (
        snapshot.groupby(
            "status",
            as_index=False
        )["stock"].sum()
    )

    history = sales.copy()

    history["week"] = (
        history["date"]
        .dt.to_period("W-SUN")
        .dt.start_time
        .dt.strftime("%Y-%m-%d")
    )

    history["profit"] = (
        history["revenue"] - history["cogs"]
    )

    weekly_sales = (
        history.groupby(
            "week",
            as_index=False
        )
        .agg(
            units=("qty", "sum"),
            revenue=("revenue", "sum"),
            cogs=("cogs", "sum"),
            profit=("profit", "sum")
        )
    )

    sales_type = (
        history.groupby(
            "sales_type",
            as_index=False
        )
        .agg(
            units=("qty", "sum"),
            revenue=("revenue", "sum"),
            profit=("profit", "sum")
        )
    )

    candidates = namespace["eligible_candidates"]

    base_matrix = namespace["base_demand_matrix"]

    products = []

    for _, row in candidates.iterrows():
        product_id = int(row["id"])

        products.append({
            "id": product_id,
            "sku": str(row["sku"]),
            "store": str(row["store"]),
            "category": str(row["category"]),
            "status": str(row["status"]),
            "stock": float(row["stock"]),
            "price": float(row["price"]),
            "ref": float(row["ref"]),
            "cost": float(row["cost"]),
            "low": float(row["low"]),
            "high": float(row["high"]),
            "elasticity": float(row["final"]),
            "age": int(row["age"]),
            "base_demand": [
                float(value)
                for value in base_matrix[product_id]
            ]
        })

    if not products:
        raise ValueError(
            "Tidak terdapat kandidat yang memenuhi kriteria."
        )

    evaluation = namespace[
        "evaluation_results"
    ].reset_index()

    weekly_test = namespace[
        "weekly_test"
    ].reset_index()

    weekly_test["week"] = (
        weekly_test["week"]
        .dt.strftime("%Y-%m-%d")
    )

    clearance = namespace["clearance_candidates"]

    portfolio = build_portfolio(products)

    payload = {
        "meta": {
            "source": "Mendeley Data",
            "doi": "10.17632/27x8mjm8k4.1",
            "division": "Junior Apparel",
            "model": "Poisson Regression",
            "start": str(
                namespace["observation_start"].date()
            ),
            "end": str(observation_end.date()),
            "validation_start": str(
                namespace["train_end"].date()
            ),
            "test_start": str(
                namespace["validation_end"].date()
            ),
            "inventory_rows": len(
                namespace["inventory_raw"]
            ),
            "sales_rows": len(
                namespace["sales_raw"]
            ),
            "apparel_inventory_rows": len(inventory),
            "apparel_sales_rows": len(sales),
            "training_rows": len(namespace["train"]),
            "validation_rows": len(namespace["validation"]),
            "testing_rows": len(namespace["test"]),
            "price_mismatch": (
                float(namespace["price_mismatch_rate"])
                * 100
            )
        },
        "overview": {
            "stock": float(snapshot["stock"].sum()),
            "sku_count": int(
                snapshot["sku"].nunique()
            ),
            "inventory_value": float(
                snapshot["inventory_value"].sum()
            ),
            "sales_units": float(history["qty"].sum()),
            "revenue": float(history["revenue"].sum()),
            "profit": float(history["profit"].sum()),
            "clearance_count": len(clearance),
            "clearance_stock": float(
                clearance["stock"].sum()
            ),
            "eligible_count": len(products),
            "eligible_stock": portfolio["initial_stock"]
        },
        "history": {
            "stock_category": records(stock_category),
            "stock_status": records(stock_status),
            "weekly_sales": records(weekly_sales),
            "sales_type": records(sales_type)
        },
        "model": {
            "metrics": records(evaluation),
            "elasticity": records(
                namespace["elasticity_results"]
            ),
            "weekly_test": records(weekly_test)
        },
        "products": products,
        "portfolio": portfolio
    }

    json.dumps(
        payload,
        allow_nan=False
    )

    return payload