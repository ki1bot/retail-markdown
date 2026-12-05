from itertools import combinations_with_replacement

import numpy as np


STRATEGIES = {
    "current": "Harga saat ini",
    "max_discount": "Diskon maksimum",
    "profit_only": "Maksimum laba",
    "dynamic": "Dynamic Markdown"
}

HORIZON = 4

EPS = 1e-8


def optimize(product, max_discount=80):
    ref, current, cost, low, high, stock, elasticity = (
        float(product[key])
        for key in (
            "ref",
            "price",
            "cost",
            "low",
            "high",
            "stock",
            "elasticity"
        )
    )

    base = np.asarray(
        product["base_demand"],
        dtype=float
    )

    if (
        not 0 <= max_discount <= 80
        or not (
            0 < cost <= current <= ref
            and low <= current <= high
            and stock > 0
            and elasticity < 0
        )
        or base.shape != (HORIZON,)
        or not np.isfinite(base).all()
        or (base < 0).any()
    ):
        raise ValueError(
            "Parameter simulasi tidak valid."
        )

    floor = max(
        cost,
        low,
        min(
            current,
            ref * (1 - max_discount / 100)
        )
    )

    grid = np.arange(
        0,
        max_discount + 1,
        5
    ) / 100

    levels = np.unique(
        np.r_[
            np.round(ref * (1 - grid), 2),
            np.round(
                ref * (1 - max_discount / 100),
                2
            ),
            current
        ]
    )

    levels = levels[
        (levels >= floor - EPS)
        & (levels <= current + EPS)
        & (levels <= high + EPS)
    ][::-1]

    indices = np.array(
        list(
            combinations_with_replacement(
                range(len(levels)),
                HORIZON
            )
        )
    )

    prices = levels[indices]

    demand = (
        base[None, :]
        * (prices / ref) ** elasticity
    )

    remaining = np.full(
        len(indices),
        stock
    )

    beginning = np.zeros_like(prices)
    sold = np.zeros_like(prices)
    ending = np.zeros_like(prices)

    for week in range(HORIZON):
        beginning[:, week] = remaining

        sold[:, week] = np.minimum(
            remaining,
            demand[:, week]
        )

        remaining = np.maximum(
            0,
            remaining - sold[:, week]
        )

        ending[:, week] = remaining

    profit = (prices - cost) * sold

    totals = profit.sum(axis=1)

    feasible = remaining < EPS

    if feasible.any():
        best = int(
            np.argmax(
                np.where(
                    feasible,
                    totals,
                    -np.inf
                )
            )
        )
    else:
        best = int(
            np.lexsort(
                (
                    -totals,
                    remaining.round(8)
                )
            )[0]
        )

    choices = {
        "current": 0,
        "max_discount": len(indices) - 1,
        "profit_only": int(totals.argmax()),
        "dynamic": best
    }

    return {
        "feasible": bool(feasible.any()),
        "scenario_count": len(indices),
        "strategies": {
            key: [
                {
                    "week": t + 1,
                    "beginning": float(beginning[i, t]),
                    "price": float(prices[i, t]),
                    "discount": float(
                        (1 - prices[i, t] / ref) * 100
                    ),
                    "demand": float(demand[i, t]),
                    "sold": float(sold[i, t]),
                    "remaining": float(ending[i, t]),
                    "profit": float(profit[i, t]),
                    "revenue": float(
                        prices[i, t] * sold[i, t]
                    )
                }
                for t in range(HORIZON)
            ]
            for key, i in choices.items()
        }
    }