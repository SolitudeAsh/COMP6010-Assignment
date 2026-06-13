import unittest
import Stage_1_Basics as S1
from Stage_2_IngredientData import IngredientData
from Stage_3_Inventory import Inventory
from Stage_4_Kitchen import Kitchen


class HiddenTests(unittest.TestCase):

    # =====================================
    # Stage 1 Hidden Tests
    # =====================================

    def test_analysis_hidden(self):

        # bools before ints
        self.assertEqual(False, S1.analysis(True))
        self.assertEqual(True, S1.analysis(False))

        # strange numeric cases
        self.assertEqual(":)", S1.analysis(-0.0))
        self.assertEqual(0.5, S1.analysis(2))
        self.assertEqual(-0.25, S1.analysis(-4))

        # short strings
        self.assertEqual(42, S1.analysis("abcd"))

        # exactly 5 chars
        self.assertEqual("ae", S1.analysis("abcde"))

        # non-supported types
        self.assertEqual(42, S1.analysis({}))
        self.assertEqual(42, S1.analysis(set()))

    def test_number_time_hidden(self):

        # bools should NOT count as ints
        self.assertEqual("No numbers", S1.number_time(True, True))
        self.assertEqual("One number", S1.number_time(True, 4))

        # negative even/odd
        self.assertEqual(None, S1.number_time(-2, -4))
        self.assertEqual(2, S1.number_time(-3, -5))

        # mixed parity
        self.assertEqual(1, S1.number_time(-1, 2))
        self.assertEqual(1, S1.number_time(2, -1))

        # floats
        self.assertEqual("No numbers", S1.number_time(1.0, 2.0))

    def test_is_more_than_double_hidden(self):

        self.assertEqual(True, S1.is_more_than_double(1000, 499.99))
        self.assertEqual(False, S1.is_more_than_double(1000, 500))

        self.assertEqual(True, S1.is_more_than_double(-1, -1))
        self.assertEqual(False, S1.is_more_than_double(-2, -1))

        # bools invalid
        self.assertEqual("Oh no", S1.is_more_than_double(True, 1))
        self.assertEqual("Oh no", S1.is_more_than_double(1, False))

    def test_redact_hidden(self):

        self.assertEqual("", S1.redact(""))
        self.assertEqual("x", S1.redact("A"))
        self.assertEqual("0", S1.redact("a"))
        self.assertEqual("X", S1.redact("9"))

        self.assertEqual("x0X!", S1.redact("Aa1!"))

        # invalid input
        self.assertIsNone(S1.redact(True))
        self.assertIsNone(S1.redact([]))

    def test_is_better_wine_than_hidden(self):

        wine1 = {
            "vintage": 2000,
            "country": "France",
            "price": 100
        }

        wine2 = {
            "vintage": 1990,
            "country": "Italy",
            "price": 1000
        }

        # French takes precedence
        self.assertTrue(S1.is_better_wine_than(wine1, wine2))

        # identical wines
        self.assertFalse(S1.is_better_wine_than(wine1, wine1))

        # older if same category
        wine3 = {
            "vintage": 1980,
            "country": "France",
            "price": 100
        }

        self.assertTrue(S1.is_better_wine_than(wine3, wine1))

    def test_best_wine_hidden(self):

        wines = [
            {"vintage": 2020, "country": "Italy", "price": 100},
            {"vintage": 1990, "country": "France", "price": 100},
            {"vintage": 1980, "country": "France", "price": 1000},
        ]

        self.assertEqual(2, S1.best_wine(wines))

        self.assertIsNone(S1.best_wine([]))

    def test_country_game_hidden(self):

        self.assertEqual(0, S1.country_game([]))
        self.assertEqual(0, S1.country_game(["hello"]))

        self.assertEqual(
            3,
            S1.country_game(["apple", "egg", "grape", "elephant"])
        )

        # empty strings
        self.assertEqual(
            1,
            S1.country_game(["abc", "", "cat", "tiger"])
        )

    def test_board_plane_hidden(self):

        self.assertEqual("", S1.board_plane("", ""))

        self.assertEqual(
            "AAABAAABBB",
            S1.board_plane("AAAAAA", "BBBB")
        )

        self.assertEqual(
            "ABCdEF",
            S1.board_plane("ABCEF", "d")
        )

        self.assertIsNone(S1.board_plane(None, "ABC"))
        self.assertIsNone(S1.board_plane("ABC", None))

    # =====================================
    # Stage 2 Hidden Tests
    # =====================================

    def test_ingredientdata_hidden(self):

        ingr = IngredientData(True, "apple", False)

        # THESE MAY FAIL IN YOUR CURRENT CODE
        self.assertEqual(0, ingr.id)
        self.assertEqual(0, ingr.quantity)

        ingr = IngredientData(5, "apple", 10)

        self.assertEqual(5, ingr.id)
        self.assertEqual("apple", ingr.name)
        self.assertEqual(10, ingr.quantity)

        self.assertEqual(
            "IngredientData(5,name=apple,quantity=10)",
            str(ingr)
        )

    # =====================================
    # Stage 3 Hidden Tests
    # =====================================

    def test_inventory_hidden(self):

        inv = Inventory(["apple", "banana", "apple"])

        self.assertEqual(2, inv.num_ingr)

        self.assertEqual("apple", inv.get_ingredient_by_id(0).name)
        self.assertEqual("banana", inv.get_ingredient_by_id(1).name)

        self.assertIsNone(inv.get_ingredient_by_id(True))
        self.assertIsNone(inv.get_ingredient_by_id(5))

        self.assertIsNone(inv.get_ingredient_by_name(123))

        result = inv.add_amount_of_ingredient(0, 5)

        self.assertEqual(5, result.quantity)

        # negative quantity allowed?
        result = inv.add_amount_of_ingredient(0, -2)

        self.assertEqual(3, result.quantity)

    def test_new_ingredient_hidden(self):

        inv = Inventory(["apple"])

        old = inv.new_ingredient("apple")

        self.assertEqual(0, old.id)

        new = inv.new_ingredient("banana")

        self.assertEqual(1, new.id)
        self.assertEqual("banana", new.name)

    # =====================================
    # Stage 4 Hidden Tests
    # =====================================

    def test_kitchen_hidden(self):

        ingredients = ["apple", "banana"]
        recipes = [
            [0, 1],
            [0, 0]
        ]

        kitchen = Kitchen(ingredients, recipes)

        # initially not ready
        self.assertFalse(kitchen.is_recipe_ready(0))

        # buy ingredients
        kitchen.buy_ingredient(0, 2)
        kitchen.buy_ingredient(1, 1)

        self.assertTrue(kitchen.is_recipe_ready(0))
        self.assertTrue(kitchen.is_recipe_ready(1))

        # cook recipe
        self.assertTrue(kitchen.cook(0))

        # quantities reduced
        self.assertEqual(
            1,
            kitchen.inventory.get_ingredient_by_id(0).quantity
        )

        self.assertEqual(
            0,
            kitchen.inventory.get_ingredient_by_id(1).quantity
        )

        # recipe no longer ready
        self.assertFalse(kitchen.is_recipe_ready(0))

    def test_kitchen_invalid_hidden(self):

        kitchen = Kitchen(["apple"], [[0]])

        self.assertIsNone(kitchen.is_recipe_ready(True))
        self.assertIsNone(kitchen.cook(False))

        self.assertIsNone(kitchen.buy_ingredient(True, 5))
        self.assertIsNone(kitchen.buy_ingredient(0, True))

        self.assertIsNone(kitchen.get_ingredient_table(-1))

    def test_get_ingredient_table_hidden(self):

        kitchen = Kitchen(
            ["apple", "banana"],
            [[0, 0, 1]]
        )

        expected = {
            "apple": 2,
            "banana": 1
        }

        self.assertEqual(
            expected,
            kitchen.get_ingredient_table(0)
        )


if __name__ == "__main__":
    unittest.main()