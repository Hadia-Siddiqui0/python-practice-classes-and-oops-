class Clinic:
    doc_reg={}
    pat_reg={}
    admin_reg={}
    book_appo={}

    def __init__(self,name,email,role):
        self.name=name
        self.email=email
        self.role=role
        self.booked_appointment=[]
    def doc_registration(self,specialization,slots):
        if self.email in self.doc_reg:
            print("you are already registered")
        else:
            if self.role == "doctor":
                if ( self.name.strip() or  self.email.strip()):
                    doctor_obj=Doctor(self.name,slots)
                    Clinic.doc_reg[self.email] = doctor_obj
                    print(f"Dr.{self.name} is registered")
                else:
                    print("invalid input")
            else:
                print("you are not doctor")
            
    def pat_registration(self):
        if self.email in self.pat_reg:
            print("you are already registered")
            return
        
        if self.role != "patient":
            print("you are not patient")
            return
        
        if ( self.name.strip() and  self.email.strip()):
            pat_obj=Patient(self.name,self.email)
            Clinic.pat_reg[self.email]=pat_obj
            print(f"ALHAMDULILAH! {self.name} is registered")
        else:
            print("invalid input")

    def admin_registration(self):
        if self.email in self.admin_reg:
            print("you are already registered")
            return
        
        if self.role != "admin":
            print("you are not admin")
            return
        
        if ( self.name.strip() and  self.email.strip()):
            Clinic.admin_reg[self.email]=self.name
            print(f"ALHAMDULILAH! {self.name} is registered as admin")
        else:
            print("invalid input")
                
    def remove_doc(self):
        if self.email in Clinic.doc_reg:
            Clinic.doc_reg.pop(self.email)
            print("your registration is cancelled")
        else:
            print("you are already not registered")

    def remove_pat(self):
        if self.email in Clinic.pat_reg:
            Clinic.pat_reg.pop(self.email)
            print("your registration is cancelled")
        else:
            print("you are already not registered")

    def find_doc_by_name(self,name):
        if name in Clinic.doc_reg:
            print(name)    

    def view_doc_registration(self):
        if self.role == "admin":
            if not Clinic.doc_reg:
                print("No registrations till now.")
            else:
                for email, doctor in Clinic.doc_reg.items():
                    print(f"Email: {email}")
                    print(f"Doctor Name: Dr.{doctor.name}")
                    print(f"Available Slots: {doctor.slots}")
                    print("-" * 30)
        else:
            print("only admin can see")
    
    def view_pat_registration(self):
        if self.role != "admin":
            print("you are not admin")
            return
        
        if Clinic.pat_reg:
            for pat in Clinic.pat_reg:
                print(f"{pat}")
        else:
            print("no registration till now")

    def book_appointment(self, doctor_name):       
        if self.email in Clinic.pat_reg:
            if doctor_name in Clinic.doc_reg:
                patient = Clinic.pat_reg[self.email]  
                doctor = Clinic.doc_reg[doctor_name] 
                if doctor.slots_available():
                    doctor.reduce_slots()
                    patient.add_appointment(doctor_name)
                    Clinic.book_appo[self.email]=doctor_name
                    print(f"ALHAMDULILAH! {self.name} appo with Dr.{doctor.name} is booked now")
                else:
                    print(f"no more appo of Dr.{doctor_name} today")
            else:
                print("doctor you are not registered")
        else:
            print("please register yourself first as patient")

    def cancel_appointment(self,doctor_name):
        if self.email in Clinic.pat_reg:
            if doctor_name in Clinic.doc_reg:
                if self.email in Clinic.book_appo:
                    patient = Clinic.pat_reg[self.email]  
                    doctor = Clinic.doc_reg[doctor_name] 
                    doctor.increase_slots()
                    patient.remove_appointment(doctor_name)
                    Clinic.book_appo.pop(self.email)
                    print(f"your registration with doc {doctor_name} is cancelled")
            else:
                print(f"we have no dr.{doctor_name}")
        else:
            print("you are not registered as patient")
    
class Doctor:
    def __init__(self,name,slots):
        self.name=name
        self.slots=slots

    def slots_available(self):
        if self.slots >= 1:
            return True
        return False
    def reduce_slots(self):
        self.slots=self.slots-1
        return True
        
    def increase_slots(self):
        self.slots = self.slots+1
        return f"Dr.{self.name}"

class Patient:

    def __init__(self,patient_name,email):
        self.patient_name=patient_name
        self.email=email
        self.operation=[]
        self.booked_appointment={}


    def add_appointment(self,doctor):       
        self.booked_appointment[self.patient_name]=doctor
        self.operation.append(f"{self.patient_name} had booked an appoinment")
        return True
            

    def remove_appointment(self,doctor):
        self.booked_appointment.pop(self.patient_name)
        self.operation.append(f"your apoinment with {doctor} is cancelled")
        return True

    def view_operaation(self):
        if self.operation:
            for op in self.operation:
                print(f"{op}")
        else:
            print("no operation has done till now")

doctor_1=Clinic("Shazia Kazmi","shazia2@gmail.com","doctor")
doctor_2=Clinic("Areeba raza","areeba123@gmail.com","doctor")
patient_3=Clinic("Hadia","hadia12@gmail.com","patient")
patient_2=Clinic("Amna","amna@gmail.com","patient")
patient_1=Clinic("naima","naim@gmail.com","patient")
patient_4=Clinic("anna","hfjej@gmail.com","patient")
patient_5=Clinic(" rfvs","tyuk","patient")
admin_1=Clinic("anaya","ahaiw@gmail.com","admin")

admin_1.admin_registration()
doctor_1.doc_registration("Homeopathician",2)
doctor_2.doc_registration("dentist",3)
patient_1.pat_registration()
patient_2.pat_registration()
patient_3.pat_registration()
patient_5.pat_registration()
patient_5.remove_pat()
patient_3.book_appointment("shazia2@gmail.com")
patient_2.book_appointment("shazia2@gmail.com")
patient_2.cancel_appointment("shazia2@gmail.com")
patient_1.book_appointment("shazia2@gmail.com")
doctor_2.remove_doc()
admin_1.view_doc_registration()
admin_1.view_pat_registration()

# patient_3.book_appointment("hadia12@gmail.com",doctor_1)