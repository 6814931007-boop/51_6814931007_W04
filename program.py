class Program:
    def __init__(self, programName, faculty):
        self._programName = programName
        self._faculty = faculty

    def __str__(self):
        return f"สาขาวิชา : {self.programName} ({self.faculty})"

    @property
    def programName(self):
        return self._programName

    @programName.setter
    def programName(self, value):
        self._programName = value

    @property
    def faculty(self):
        return self._faculty

    @faculty.setter
    def faculty(self, value):
        self._faculty = value
