class Paper:
    def __init__(self, printed: bool = False, signed: bool = False, stamped: bool = False):
        self.printed = printed
        self.signed = signed
        self.stamped = stamped

    def __str__(self):
        return "Printed: " + str(self.printed) + " Signed: " + str(self.signed) + " Stamped: " + str(self.stamped)
