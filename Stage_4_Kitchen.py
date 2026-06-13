from Stage_3_Inventory import Inventory


class Kitchen:

    def __init__(self, ingredient_names, recipes):
        # Initialize inventory and store recipes
        self.inventory = Inventory(ingredient_names)
        self.recipes = recipes

    def is_recipe_ready(self, recipe_id):
        # Validate recipe_id (exclude bool)
        if not isinstance(recipe_id, int) or isinstance(recipe_id, bool):
            return None

        if recipe_id < 0 or recipe_id >= len(self.recipes):
            return None

        recipe = self.recipes[recipe_id]

        required = {}

        # Count required ingredients
        for ingr_id in recipe:
            ingr = self.inventory.get_ingredient_by_id(ingr_id)
            if ingr is None:
                return None
            required[ingr_id] = required.get(ingr_id, 0) + 1

        # Check if inventory has enough
        for ingr_id, amount in required.items():
            if self.inventory.get_ingredient_by_id(ingr_id).quantity < amount:
                return False

        return True

    def buy_ingredient(self, ingredient_id, amount_to_buy):
        # Validate inputs
        if (
            not isinstance(ingredient_id, int) or isinstance(ingredient_id, bool)
            or not isinstance(amount_to_buy, int) or isinstance(amount_to_buy, bool)
            or amount_to_buy < 0
        ):
            return None

        ingr = self.inventory.get_ingredient_by_id(ingredient_id)
        if ingr is None:
            return None

        # Increase quantity
        ingr.quantity += amount_to_buy
        return ingr.quantity

    def cook(self, recipe_id):
        # Validate recipe_id
        if not isinstance(recipe_id, int) or isinstance(recipe_id, bool):
            return None

        if recipe_id < 0 or recipe_id >= len(self.recipes):
            return None

        recipe = self.recipes[recipe_id]

        required = {}

        # Count ingredients needed
        for ingr_id in recipe:
            ingr = self.inventory.get_ingredient_by_id(ingr_id)
            if ingr is None:
                return None
            required[ingr_id] = required.get(ingr_id, 0) + 1

        # Check if enough ingredients
        for ingr_id, amount in required.items():
            if self.inventory.get_ingredient_by_id(ingr_id).quantity < amount:
                return False

        # Deduct used ingredients
        for ingr_id, amount in required.items():
            self.inventory.get_ingredient_by_id(ingr_id).quantity -= amount

        return True

    def get_ingredient_table(self, recipe_id):
        # Validate recipe_id
        if not isinstance(recipe_id, int) or isinstance(recipe_id, bool):
            return None

        if recipe_id < 0 or recipe_id >= len(self.recipes):
            return None

        recipe = self.recipes[recipe_id]
        table = {}

        # Count ingredients by NAME (not ID)
        for ingr_id in recipe:
            ingr = self.inventory.get_ingredient_by_id(ingr_id)
            if ingr is None:
                return None

            name = ingr.name
            table[name] = table.get(name, 0) + 1

        return table