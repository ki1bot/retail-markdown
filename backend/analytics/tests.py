from django.test import SimpleTestCase

from .services.optimizer import optimize


class OptimizerTests(SimpleTestCase):

    def setUp(self):
        self.product = {
            "ref": 100,
            "price": 100,
            "cost": 40,
            "low": 50,
            "high": 100,
            "stock": 100,
            "elasticity": -2,
            "base_demand": [
                10,
                10,
                10,
                10
            ]
        }

    def test_stock_conservation(self):
        result = optimize(self.product)

        plan = result["strategies"]["dynamic"]

        sold = sum(
            row["sold"]
            for row in plan
        )

        remaining = plan[-1]["remaining"]

        self.assertAlmostEqual(
            sold + remaining,
            self.product["stock"]
        )

    def test_price_constraints(self):
        result = optimize(self.product)

        plan = result["strategies"]["dynamic"]

        for row in plan:
            self.assertGreaterEqual(
                row["price"],
                self.product["cost"]
            )

            self.assertGreaterEqual(
                row["price"],
                self.product["low"]
            )

        for previous, current in zip(
            plan,
            plan[1:]
        ):
            self.assertGreaterEqual(
                previous["price"],
                current["price"]
            )

    def test_infeasible_target(self):
        result = optimize(
            self.product,
            max_discount=0
        )

        self.assertFalse(
            result["feasible"]
        )

    def test_feasible_target(self):
        result = optimize(
            self.product,
            max_discount=80
        )

        self.assertTrue(
            result["feasible"]
        )

    def test_existing_markdown(self):
        self.product.update({
            "price": 15,
            "cost": 10,
            "low": 10
        })

        result = optimize(
            self.product,
            max_discount=20
        )

        for row in result["strategies"]["dynamic"]:
            self.assertEqual(
                row["price"],
                15
            )

    def test_invalid_discount(self):
        with self.assertRaises(ValueError):
            optimize(
                self.product,
                max_discount=90
            )