from .optimizer import HORIZON, STRATEGIES, optimize


def build_portfolio(products, max_discount=80):
    initial_stock = sum(
        product["stock"]
        for product in products
    )

    plans = [
        optimize(product, max_discount)
        for product in products
    ]

    weekly = []
    summary = []

    for strategy, label in STRATEGIES.items():
        strategy_weeks = []

        for index in range(HORIZON):
            rows = [
                plan["strategies"][strategy][index]
                for plan in plans
            ]

            beginning = sum(
                row["beginning"]
                for row in rows
            )

            remaining = sum(
                row["remaining"]
                for row in rows
            )

            sold = sum(
                row["sold"]
                for row in rows
            )

            revenue = sum(
                row["revenue"]
                for row in rows
            )

            profit = sum(
                row["profit"]
                for row in rows
            )

            weighted_discount = sum(
                row["discount"] * row["beginning"]
                for row in rows
            )

            item = {
                "strategy": strategy,
                "label": label,
                "week": index + 1,
                "beginning": beginning,
                "remaining": remaining,
                "sold": sold,
                "demand": sum(
                    row["demand"]
                    for row in rows
                ),
                "revenue": revenue,
                "profit": profit,
                "discount": (
                    weighted_discount / beginning
                    if beginning > 0
                    else None
                ),
                "sell_through": (
                    (initial_stock - remaining)
                    / initial_stock * 100
                    if initial_stock > 0
                    else 0
                ),
                "margin": (
                    profit / revenue * 100
                    if revenue > 0
                    else None
                )
            }

            weekly.append(item)
            strategy_weeks.append(item)

        summary.append({
            "strategy": strategy,
            "label": label,
            "sold": sum(
                row["sold"]
                for row in strategy_weeks
            ),
            "profit": sum(
                row["profit"]
                for row in strategy_weeks
            ),
            "remaining": strategy_weeks[-1]["remaining"],
            "sell_through": strategy_weeks[-1]["sell_through"]
        })

    return {
        "initial_stock": initial_stock,
        "candidate_count": len(products),
        "feasible_count": sum(
            plan["feasible"]
            for plan in plans
        ),
        "max_discount": max_discount,
        "weekly": weekly,
        "summary": summary
    }