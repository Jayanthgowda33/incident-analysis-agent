class StateMachine:
    def __init__(self):
        self.state = "TRIAGE"

    def next(self):
        if self.state == "TRIAGE":
            self.state = "INVESTIGATE"
        elif self.state == "INVESTIGATE":
            self.state = "HYPOTHESIZE"
        elif self.state == "HYPOTHESIZE":
            self.state = "VERIFY"
        elif self.state == "VERIFY":
            self.state = "REPORT"
        else:
            self.state = "DONE"
        return self.state