# - - - class declaration - - -
class Student:
    Fachrichtung = ["Tech", "Mgmt", "Orgn"]
    
    def __init__(self, vorname: str, gesch: str, alter: int, fach: str):
        self.__vorname = vorname
        self.gesch = gesch
        self.__alter = alter
        if fach not in Student.Fachrichtung: raise ValueError("Das haben wir nicht")
        self.fach = fach
        print(f"Hallo. Ich bin {self.__vorname}. Ich bin {self.__alter} ja und studiere {self.fach}")

    def hat_geburtstag(self):
        self.__alter += 1
        print(f"Hz.Gw. {self.__vorname}. Du bist {self.__alter} geworden.")

    def wechseln_fachrichtung(self, new_fach: str):
        if new_fach not in Student.Fachrichtung: raise ValueError("Das haben wir nicht")
        print(f"Std. {self.__vorname} wechselt von {self.fach} auf {new_fach}")
        self.fach = new_fach

    def __str__(self):
        """__str__ is a python built-in method called if an object is printed."""
        return f"obj {self.__vorname} created"

# - - - main block - - - 
if __name__ == "__main__":
    var_susi = Student("Susi", "w", 22, "Tech")
    var_benno = Student("Benno", "m", 24, "Mgmt")
    
    print(f"\n   {var_benno}   \n")
    print(f"\n   {var_susi}   \n")
    
    var_benno.hat_geburtstag()
    var_benno.hat_geburtstag()
    
    var_susi.hat_geburtstag()
    var_susi.hat_geburtstag()

    #var_susi.__alter += 1000
    #print(f"\n  susi alter: {var_susi.__alter}\n")
    #var_susi.__vorname = "Angela"
    #print(f"\n  susi name: {var_susi.__vorname}\n")
    
    var_susi.wechseln_fachrichtung("Orgn")
    #var_susi.wechseln_fachrichtung("Botanik")
    
    print("ciao. bello.")


# OUTPUT
# - - - -
##/anwp-oop-uml_wilfried_teichert/a10_class_student.py
##Hallo. Ich bin Susi. Ich bin 22 ja und studiere Technik
##Hallo. Ich bin Benno. Ich bin 24 ja und studiere Mnhat_geburtstag
##Hz.Gw. Benno. Du bist 25 geworden.
##Hz.Gw. Benno. Du bist 26 geworden.
##Std. Susi wechselt von Technik auf Orgn
##ciao. bello.
