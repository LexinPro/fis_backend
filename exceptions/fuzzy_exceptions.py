class FisNotFoundException(Exception):
    def __init__(self):
        self.status = 404
        super().__init__(f"FIS configuration not found")


class UserNotHaveFisException(Exception):
    def __init__(self):
        self.status = 400
        super().__init__("User doesn`t have this FIS configuration")