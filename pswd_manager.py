import csv
import os
import time
from cryptography.fernet import Fernet
import io 

def clear_screen():
    if os.name=='nt':
        os.system('cls')
    else:
        os.system('clear')


def gen_key():
    #a key hsas to be generated, for thaat .key file will be created
    key_file='secret.key'             #working both as a string and a file name

    try:
        with open(key_file, 'rb') as f:
            return f.read()
    except FileNotFoundError:
        # print(f"...................GENERATING ENCRYPTION KEY................")
        key=Fernet.generate_key()
        with open(key_file, 'wb') as f:
            f.write(key)
            # print(f"..............ENCRYPTION KEY CREATED.....................")
            return key
    


class PasswordManager:
    def __init__(self, filename="passwords.csv"):
        self.filename = filename
        self.fieldnames=["website", "username", "password"]
        self.key=gen_key()          
        self.cipher=Fernet(self.key)       #fernet object
        self.passwords = self.load_passwords() # State Management, value of data will come here, mtlb webs, usenm, pswd as dictionary
        

    def load_passwords(self):
        data=[]
        try:
            if os.path.exists(self.filename):
                with open(self.filename, mode='rb') as f:
                    encrypted_data=f.read()                      #stored as bytes

                decrypted_bytes=self.cipher.decrypt(encrypted_data)              #get decrypted as bytes
                csv_string=decrypted_bytes.decode('utf-8')                       #bytes-> string

                csv_reader=csv.DictReader(io.StringIO(csv_string))
                for row in csv_reader:
                    data.append(row)

            return data        
        except Exception as e:
            print(f"ERRROR IN OPENING THE FILE : {e}")
            return []





    # def _load_passwords(self):
    #     data=[]
    #     try:
    #         if os.path.exists(self.filename):     #it was os.path.exist earlier 
    #             with open(self.filename, mode='r', newline='') as csvr:
    #                 myreader=csv.DictReader(csvr)
    #                 for row in myreader:
    #                     data.append(row)
    #         return data          #goes to self.pswd
        
    #     except Exception as e:
    #         print(f'ERROR IN LOADING FILE : {e}')
    #         return []
            
       
    def add_password(self, website, username, password):
        new_entry={'website': website, 'username': username, 'password': password}
        self.passwords.append(new_entry)
        self.save_passwords()
        print(f'PASSWORD ADDDED AND SAVED :) ')

    def get_password(self, website):     #binary search if more data is saved
        for entry in self.passwords:
            if entry.get('website').lower()==website.lower():
                return entry
        return None
       
    def save_passwords(self):                   #wrting data to memory -> encrypt it -> write encrypted data into file
        try:
            output=io.StringIO()            #making file in ram
            mywriter=csv.DictWriter(output, fieldnames=self.fieldnames)     #writing 
            mywriter.writeheader()

            mywriter.writerows(self.passwords)
            #print("LETS SEE WHAT IS SAVED TILL YET IN BUFFER : ",output.getvalue())         #debug
            #print(output.getvalue().encode('utf-8'))

            csv_string=output.getvalue()                 #get us whatever is there in the "output"(io.StringIO object)
            csv_bytes=csv_string.encode('utf-8')          #text->bytes
            encrypted_data=self.cipher.encrypt(csv_bytes)       #fernet obj has encrypt method


            with open(self.filename, mode='wb') as f:
                f.write(encrypted_data)
                f.seek(0)

            # with open (self.filename, mode='rb') as fr:
            #     print(fr.read())

        except Exception as e:
            pass
            print(f"ERROR  in saving pswd :( {e}")



    # def _save_passwords(self):
    #     try:
    #         with open(self.filename, mode='w', newline='') as csvw:
    #             mywriter=csv.DictWriter(csvw,fieldnames=self.fieldnames)
    #             mywriter.writeheader()   #for header row
    #             mywriter.writerows(self.passwords)   #for writing data row
            
    #     except Exception as e:
    #         print(f'ERROR :( {e}')
        

    def delete_entry(self, website):
        initial_cnt=len(self.passwords)
        self.passwords=[
            entry 
            for entry in self.passwords
            if entry.get("website").lower()!=website.lower()
        ]

        if initial_cnt>len(self.passwords):
            self.save_passwords()
            print(f"PASSWORD DETETED FOR WEBSITE, {website}")
        else:
            print(f"ENTRY FOR {website} not found")
        






manager=PasswordManager("myvault.csv")
# manager.load_passwords()
manager.save_passwords()

while True:
    print("\n")
    print("="*100)
    print(".....................................PASSWORD MANAGER MENU..........................................")
    print("="*100)
    print("1. ADD New Password")
    print("2. VIEW All Passwords")
    print("3. EXIT")
    print("4. SEARCH Password by Website")
    print("5. DELETE Password by Website")

    try:
        choice = int(input("ENTER THE CHOICE (1-5): "))
    except ValueError:
        print("[ERROR] Please enter a number between 1 and 5.")
        continue
    
    #add
    if choice==1:               
        print(f'-----------ENTER THE FOLLOWING DETAILS-----')
        website=input("ENTER THE WEBSITE : ")
        username=input("ENTER THE USERNAME : ")
        password=input("ENTER THE PASSWORD : ")
        manager.add_password(website, username, password)

    
    #view
    elif choice==2:     
        print("\n")      
        print(f'---------VIEWING ALL PASSWORD-----------')
        print(f'MAKING SURE NO ONE IS PEEPING ON YOUR SCREEN')

        if not manager.passwords:
            print("NO PASSWORD SAVED YET :| ")
        else:
            print(f'PREPARING TO DISPLAY SENSITIVE DATA...........only for 2 sec')
            time.sleep(1)
            for entry in manager.passwords:
                print(f"WEBSITE: {entry['website']}, USERNAME:{entry['username']}, PASSWORD:{entry['password']}")

            time.sleep(5)
            clear_screen()
            print("..........RETURNING TO MAIN MENU...........")
    
    
    #exit
    elif choice==3:
        print("\n")
        # time.sleep(2)
        print(".............EXITING FROM PASSWORD MANAGER.............")
        break

    
    #search
    elif choice==4:
        website=input("ENTER THE WEBSITE TO SEARCH FOR : ")
        result=manager.get_password(website)

        if result:
            print("LOADING SENSITIVE INFORMATION...PLZ WAIT")
            print("........FOUND........")
            time.sleep(2)
            print(f"WEBSITE: {result['website']}, USER: {result['username']}, PASSWORD:{result['password']}")
        else:
            print(f"NO ENTRY FOUNF FOR {website}  :( ")   


    #delete
    elif choice==5:
        website=input("ENTER THE WESBITE TO SEARCH FOR: ")
        manager.delete_entry(website)


    else:
        print("WRONG CHOICE ENTERED....PLZ SELECT ONE FROM MAIN MENU")

