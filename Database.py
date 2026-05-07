import sqlite3 #import library for sql database functionality
import json #watchlist will be stored as json text
from WebScraper import Product  #product class from WebScraper.py

class Database: #database class
    def __init__(self):
        #establish database connection. Creates new database if doesnt exist
        self.db_connection = sqlite3.connect("Accounts.db")
        self.cursor = self.db_connection.cursor()
        try: #create users table in database
            self.cursor.execute("""CREATE TABLE users(
                        EmailAddress text,
                        Password text,
                        Watchlist text,
                        PRIMARY KEY (EmailAddress)
                                );""")
            self.db_connection.commit()
        except sqlite3.OperationalError: #if table already exists
            pass

    def quit(self): #disconnect from database
        self.db_connection.close()

    def cipher_password(self,entered_password): #caesar cipher
        #generates list of all characters (ASCII 33 to 126)
        characters = [chr(i) for i in range(33,127)]
        ciphered_password = ""
        for letter in entered_password:
            ascii_value = ord(letter) #ASCII value of character
            if ascii_value <= 96: #shifted cannot be > 126
                #shifts 30 characters up
                new_ascii_value = ascii_value + 30
            else:
                #if shifts to after 126 go back to 33
                new_ascii_value = ascii_value - 63
            new_letter = chr(new_ascii_value)
            ciphered_password += new_letter
        return ciphered_password
  

    #checks that entered email address and password are correct
    def compare_details(self,entered_email,entered_password):
        #gets password of the specified email address from users table.
        self.cursor.execute("SELECT Password FROM users WHERE EmailAddress='"+entered_email+"'")
        stored_password = self.cursor.fetchone() #gets password field
        self.db_connection.commit()
        if stored_password == None: #if email address not found
            return "Account Does Not Exist. Please Create an Account."
        else:
            stored_password = stored_password[0]  #only indexes if not None
        ciphered_password = self.cipher_password(entered_password) #cipher entered password
        if ciphered_password == stored_password: #if password is correct
            return "Valid"
        else:
            return "Entered Password is Incorrect."
    
    #creates a new user
    def create_user(self,user):
        #checks if email already exists in database
        self.cursor.execute("SELECT Password FROM users WHERE EmailAddress='"+user.get_email()+"'")
        stored_password = self.cursor.fetchone()
        self.db_connection.commit()
        if stored_password == None:  #if email does not already exist, create new user record
            self.cursor.execute("INSERT INTO users VALUES (:EmailAddress, :Password, :Watchlist)",
                                {"EmailAddress":user.email,"Password":user.password,"Watchlist":"[]"})
            self.db_connection.commit()
            return "Account Created Successfully."
        else: #otherwise account already exists so do not create account
            return "Account Already Exists. Please Login."

    #gets the watchlist stored in the database and converts it to array of product objects
    def get_stored_watchlist(self,user):
        #get watchlist json text
        self.cursor.execute("SELECT Watchlist FROM users WHERE EmailAddress='"+user.get_email()+"'")
        stored_watchlist = self.cursor.fetchone()[0]
        self.db_connection.commit()
        json_watchlist = json.loads(stored_watchlist) #convert to list
        if json_watchlist != []:  #if not empty list
            for item in json_watchlist: #convert to list of product objects
                user.add_to_watchlist(Product(item[0],item[1],item[2]))
    
    def save_watchlist(self,user):
        #convert list of products to json format
        json_watchlist = [[product.name,product.price,product.url] for product in user.get_watchlist()]
        watchlist_to_store = json.dumps(json_watchlist) #convert to json text
        self.cursor.execute("""
                            UPDATE users 
                            SET Watchlist = :watchlist 
                            WHERE EmailAddress = :email;""",
                    {"watchlist":watchlist_to_store,"email":user.get_email()}) #save watchlist
        self.db_connection.commit()

    #updates stored password
    def update_password(self,user):
        self.cursor.execute("""UPDATE users 
                    SET Password = :password 
                    WHERE EmailAddress=:email;""",
                    {"password":user.get_password(),"email":user.get_email()})
        self.db_connection.commit()


class User:  #User Class
    def __init__(self):
        self.email = None
        self.password = None
        self.watchlist = []

    def check_valid_email(self,entered_email): #email validation
        if entered_email != "":     #must not be empty string
            if not (" " in entered_email): #must not contain spaces
                if entered_email.count("@") == 1: #contains 1 "@"
                    return "Valid"
                else:
                    return "Please Enter a Valid Email Address."
            else:
                return "Email Address Should Not Contain Spaces."
        else:
            return "Please Enter Details." #if empty string
        
    #password validation
    def check_valid_password(self,entered_password):
        if entered_password != "": #must not be empty string
            if not (" " in entered_password):#no spaces
                return "Valid"
            else:
                return "Password Should Not Contain Spaces."
        else:
            return "Please Enter Details."

    def set_email(self,new_email):
        self.email = new_email

    def get_email(self):
        return self.email

    def set_password(self,database,entered_password):
        self.password = database.cipher_password(entered_password)

    def get_password(self):
        return self.password
    
    def get_watchlist(self):
        return self.watchlist

    def add_to_watchlist(self,product):
        self.watchlist.append(product)

    def remove_from_watchlist(self,product): #removes product from watchlist
        try:
            self.watchlist.pop(self.watchlist.index(product))
        except ValueError:
            for p in self.watchlist: #for each product in watchlist
                #if same attribute values
                if p.name == product.name and p.price == product.price and p.url == product.url:
                    self.watchlist.pop(self.watchlist.index(p))


    #checks if a product is in the watchlist
    def item_in_watchlist(self,product):
        for p in self.watchlist: #for each product in watchlist
            #if same attribute values
            if p.name == product.name and p.price == product.price and p.url == product.url:
                return True
            else:
                continue
        return False
    
    def sort_watchlist(self,WEBSCRAPER,sort_order): #call the merge sort algorithm
        self.watchlist = WEBSCRAPER.product_merge_sort(self.watchlist,sort_order)


#code used for viewing contents of database during testing
if __name__ == "__main__": #if this file is run (not imported)
    database = Database() #instantiate database
    database.cursor.execute("SELECT * FROM users") #get whole users table
    database.db_connection.commit()
    print(database.cursor.fetchall()) #print all records
    database.quit() #close database connection



    #database.cursor.execute("DROP TABLE users")
    #database.db_connection.commit()
        

