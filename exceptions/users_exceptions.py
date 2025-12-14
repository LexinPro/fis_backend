class UserAlreadyExistsException(Exception):
    def __init__(self, field: str, value: str):
        self.status = 400
        self.field = field
        self.value = value
        super().__init__(f"User with {self.field} '{self.value}' already exists")

class InvalidAuthorizationException(Exception):
    def __init__(self):
        self.status = 401
        super().__init__(f"Invalid email or password")

class EmailIsInvalidException(Exception):
    def __init__(self, email: str):
        self.status = 400
        self.email = email
        super().__init__(f"Email '{self.email}' has invalid format")
