print("Tech Career Fair")
register = input("Registering? (Y/N) ")
while register.upper() == "Y":
  tickets = int(input("How many tickets are you getting? ")) #how many times it will loop
  ticketnum = 0
  while tickets >0:
    ticketnum += 1
    print("\nTicket Information", ticketnum)
    Fname = input("First name: ")
    Lname = input("Last name: ")
    email = input("Email: ")

    Address = input("Address: ")
    City = input("City: ")
    State = input("State: ")
    Zipcode = input("Zipcode:")
    Country = input("Country: ")
    tickets -= 1
    
    def Ticket(Fname,Lname,email, address, City, state, zip, country): #puts all info on function and then can call for it later
      print("""---------------------------------------------------------------------------\n
      +-------------------------------+
      |                               |
      |       Confirm Ticket""",ticketnum,"""       |
      |                               |
      +-------------------------------+
      """,
      "\nName:", Fname, Lname,
      "\nEmail:", email,
      "\nAddress:",address, City, state, zip, country)
    Ticket(Fname,Lname,email,Address, City, State, Zipcode, Country)
  break #stops the loop