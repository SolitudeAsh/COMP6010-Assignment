from Stage_2_IngredientData import IngredientData


class Inventory:

    def __init__(self, ingredient_names):
        self.data = []   # list of IngredientData objects
        seen = []        # track duplicates

        # Create unique ingredients only
        for name in ingredient_names:
            if name not in seen:
                seen.append(name)
                self.data.append(IngredientData(len(self.data), name, 0))

        self.num_ingr = len(self.data)

    def get_ingredient_by_id(self, ingredient_id):
        # Reject non-integers AND booleans
        if not isinstance(ingredient_id, int) or isinstance(ingredient_id, bool):
            return None

        # Check valid range
        if 0 <= ingredient_id < self.num_ingr:
            return self.data[ingredient_id]

        return None

    def get_ingredient_by_name(self, ingredient_name):
        if not isinstance(ingredient_name, str):
            return None

        # Linear search
        for ingr in self.data:
            if ingr.name == ingredient_name:
                return ingr

        return None

    def add_amount_of_ingredient(self, ingredient_id, amount_to_add):
        # Validate inputs
        if (
            not isinstance(ingredient_id, int) or isinstance(ingredient_id, bool)
            or not isinstance(amount_to_add, int) or isinstance(amount_to_add, bool)
        ):
            return None

        ingr = self.get_ingredient_by_id(ingredient_id)
        if ingr is None:
            return None

        # Increase quantity
        ingr.quantity += amount_to_add
        return ingr

    def new_ingredient(self, ingredient_name):
        if not isinstance(ingredient_name, str):
            return None

        # Return existing if already present
        existing = self.get_ingredient_by_name(ingredient_name)
        if existing:
            return existing

        # Otherwise create new ingredient
        new_ingr = IngredientData(self.num_ingr, ingredient_name, 0)
        self.data.append(new_ingr)
        self.num_ingr += 1

        return new_ingr