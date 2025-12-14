class FieldIsNotTypeException(Exception):
    def __init__(self, field: str, type: str):
        self.status = 400
        self.field = field
        self.type = type
        super().__init__(f"Field '{self.field}' must be a {self.type}")

class FieldIsIncorrectLengthException(Exception):
    def __init__(self, field: str, type: str, count: int):
        self.status = 400
        self.field = field
        self.type = type
        self.count = count
        super().__init__(f"Field '{self.field}' must be at {self.type} {self.count} characters")

class FieldIsRequiredException(Exception):
    def __init__(self, field: str):
        self.status = 400
        self.field = field
        super().__init__(f"Field '{self.field}' is required")

class FieldHasInvalidFormatException(Exception):
    def __init__(self, field: str, valid_chars: str):
        self.status = 400
        self.field = field
        self.valid_chars = valid_chars
        super().__init__(f"Field '{self.field}' must contain only {self.valid_chars}")