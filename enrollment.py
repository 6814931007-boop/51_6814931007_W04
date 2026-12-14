class Enrollment:
    def __init__(self, semester, year, student):
        self._semester = semester
        self._year = year
        self._student = student
        self._courses = []

    @property
    def semester(self):
        return self._semester

    @semester.setter
    def semester(self, value):
        self._semester = value

    @property
    def year(self):
        return self._year

    @year.setter
    def year(self, value):
        self._year = value

    @property
    def student(self):
        return self._student

    @student.setter
    def student(self, value):
        self._student = value

    @property
    def courses(self):
        return self._courses

    def addCourse(self, course):
        self._courses.append(course)

    def showEnrollment(self):
        print(f"=== ข้อมูลการลงทะเบียน ภาคเรียนที่ {self.semester}/{self.year} ===")
        print(self.student)
        print("-" * 50)
        total_units = 0
        for i, course in enumerate(self._courses, start=1):
            print(f"{i}. {course}")
            total_units += course.subject.subUnit
        print("-" * 50)
        print(f"รวมทั้งหมด {len(self._courses)} รายวิชา ({total_units} หน่วยกิต)")
