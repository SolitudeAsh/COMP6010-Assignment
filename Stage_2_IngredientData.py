class IngredientData:

    def __init__(self, id, name, quantity):
        # Validate id → must be integer
        self.id = id if isinstance(id, int) and not isinstance(id, bool) else 0

        # Validate name → must be string
        self.name = name if isinstance(name, str) else ""

        # Validate quantity → must be integer
        self.quantity = quantity if isinstance(quantity, int) and not isinstance(quantity, bool) else 0

    def __str__(self):
        # String representation used in printing
        return f"IngredientData({self.id},name={self.name},quantity={self.quantity})"

    def __repr__(self):
        # Same as __str__ for debugging
        return str(self)