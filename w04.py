from faculty import Faculty
from program import Program
from student import Student
from building import Building
from Room import Room
from subject import Subject
from lecturer import Lecturer
from course import Course
from enrollment import Enrollment

f1 = Faculty("คณะวิทยาการคอมพิวเตอร์และเทคโนโลยีสารสนเทศ")
p1 = Program("ภูมิสารสนเทศ", f1)
s01 = Student("684931007", "Kittiphat Phanchari", p1)

b4 = Building("4")
b35 = Building("35")

r438 = Room("438", b4)
r436 = Room("436", b4)
r434 = Room("434", b4)
r35408 = Room("35408", b35)

sub1 = Subject("9043042-55", "Standards in Geoinformatics", 3)
sub2 = Subject("9042051-55", "Object-Oriented Programming for Geoinformatics", 3)
sub3 = Subject("9043041-59", "Spatial Analysis and Modeling", 3)
sub4 = Subject("0265011-65", "Digital Literacy for Innovator", 3)
sub5 = Subject("9042052-59", "Advanced Web Programming", 3)
sub6 = Subject("9042041-55", "Database Management in Geographic Information Systems", 3)

l1 = Lecturer("อาจารย์ภูมิพัฒน์ อุ่นบ้าน")
l2 = Lecturer("อาจารย์นิทัศน์ นิลฉวี")
l3 = Lecturer("ผู้ช่วยศาสตราจารย์วิระ ศรีมาลา")
l4 = Lecturer("ผู้ช่วยศาสตราจารย์ ดร. ภูวดล บัวบางพลู")

c1 = Course(1, sub1, l1, r438)
c2 = Course(1, sub2, l2, r436)
c3 = Course(1, sub3, l3, r434)
c4 = Course(1, sub4, l4, r35408)
c5 = Course(1, sub5, l2, r436)
c6 = Course(1, sub6, l1, r438)

en1 = Enrollment(2, 2568, s01)
en1.addCourse(c1)
en1.addCourse(c2)
en1.addCourse(c3)
en1.addCourse(c4)
en1.addCourse(c5)
en1.addCourse(c6)

en1.showEnrollment()
