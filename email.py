class EmailValidatorDFA:
    def __init__(self):
        
        self.transitions = {
            "q0": {"ABC": "q1", "0-9": "q1", "@": "q8", ".": "q8", "-": "q8", "S": "q8"},
            "q1": {"ABC": "q1", "0-9": "q1", "@": "q2", ".": "q0", "-": "q0", "S": "q0"},
            "q2": {"ABC": "q3", "0-9": "q3", "@": "q8", ".": "q8", "-": "q8", "S": "q8"},
            "q3": {"ABC": "q3", "0-9": "q3", "@": "q8", ".": "q4", "-": "qS", "S": "qS"},
            "q4": {"ABC": "q5", "0-9": "q7", "@": "q8", ".": "q8", "-": "q7", "S": "q7"},
            "q5": {"ABC": "q6", "0-9": "q7", "@": "q8", ".": "q8", "-": "q7", "S": "q7"},
            "q6": {"ABC": "q6", "0-9": "q7", "@": "q8", ".": "q4", "-": "q7", "S": "q7"},
            "q7": {"ABC": "q7", "0-9": "q7", "@": "q8", ".": "q4", "-": "q7", "S": "q7"},
            "q8": {"ABC": "q8", "0-9": "q8", "@": "q8", ".": "q8", "-": "q8", "S": "q8"},
            "qS": {"ABC": "q3", "0-9": "q3", "@": "q8", ".": "q8", "-": "qS", "S": "qS"},
        }

        self.start_state = "q0"
        self.accept_states = {"q6", "q7"}

    def char_type(self, ch):
        """Classify character into DFA categories"""
        if ch.isalpha():
            return "ABC"
        elif ch.isdigit():
            return "0-9"
        elif ch == "@":
            return "@"
        elif ch == ".":
            return "."
        elif ch == "-":
            return "-"
        elif ch.isspace():
            return "S"
        else:
            return "S"  

    def validate(self, email: str) -> bool:
        state = self.start_state
        local, _, domain = email.partition("@")

        if len(local) == 0 or len(domain) == 0:
            return False
        if len(local) > 64 or len(domain) > 255:
            return False

        for ch in email:
            ctype = self.char_type(ch)
            if state not in self.transitions or ctype not in self.transitions[state]:
                return False
            state = self.transitions[state][ctype]

        if state not in self.accept_states:
            return False
        if "." not in domain:
            return False
        if domain.startswith(".") or domain.endswith("."):
            return False
        if ".." in domain:
            return False

        tld = domain.split(".")[-1]
        if len(tld) < 2 or not tld.isalpha():
            return False

        return True


# Test emails
emails = [
    "john.doe@example.com",
    "jane_doe123@sub.example.co.uk",
    "user.name+alias@gmail.com",
    "firstname-lastname@domain.io",
    "email@123.123.123.123",
    "user@domain..com",
    "user@domain!com",
    "user@domain,com",
    "@missingusername.com",
    "plainaddress",
    "user@.com",
    "email@sub-domain.example.org",
]

validator = EmailValidatorDFA()
for e in emails:
    print(f"{e}: {validator.validate(e)}")
