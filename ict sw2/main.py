from js import document

class Classmate:
    def __init__(self, name, section, favorite_subject):
        self.name = name
        self.section = section
        self.favorite_subject = favorite_subject

    def introduce(self):
        return f"Hi! I am {self.name} from {self.section}. My favorite subject is {self.favorite_subject}."

classmates = [
    Classmate("Sophia", "10-Ruby", "Math"),
    Classmate("Elijah", "10-Ruby", "CAT"),
    Classmate("Alysia", "10-Ruby", "Science"),
    Classmate("Ryan", "10-Ruby", "ICT"),
    Classmate("Riz", "10-Ruby", "SS")
]

def display_all():
    container = document.getElementById("output-list")
    container.innerHTML = "" 
    
    for person in classmates:
        p = document.createElement("p")
        p.innerText = person.introduce()
        p.className = "intro-text"
        container.appendChild(p)

def add_classmate_from_ui(*args):
    n = document.getElementById("input-name").value
    s = document.getElementById("input-section").value
    f = document.getElementById("input-subject").value

    if n and s and f:
        new_person = Classmate(n, s, f)
        classmates.append(new_person)
        
        document.getElementById("input-name").value = ""
        document.getElementById("input-section").value = ""
        document.getElementById("input-subject").value = ""
        
        display_all()

display_all()