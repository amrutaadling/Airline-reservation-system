#Global variable
ticket_list=["AI567:MUM:LON:014","AI077:MUM:LON:056", "BA896:MUM:LON:067", "SI267:MUM:SIN:145","AI077:MUM:CAN:060","SI267:BLR:MUM:148","AI567:CHE:SIN:015","AI077:MUM:SIN:050","AI077:MUM:LON:051","SI267:MUM:SIN:146"]

def find_passengers_flight(airline_name="AI"):
    #This function finds and returns number specified airline.
    count=0
    for i in ticket_list:
        string_list=i.split(":")
        if(string_list[0].startswith(airline_name)):
            count+=1    
    return count

def find_passengers_destination(destination):
    #This function finds and returns the number of passengers traveling to the specified destination
    count=0
    for i in ticket_list:
        string_list=i.split(":")
        if(string_list[2]==destination):
            count+=int(string_list[-1])
    return count

def find_passengers_per_flight():
    #This function finds and returns a list having number of passengers traveling per flight based on the details in the ticket_list
    passenger_list=[]
    for i in ticket_list:
        string_list=i.split(":")
        passenger_list.append(int(string_list[-1]))
    return passenger_list

def sort_passenger_list():
    #To sort the list returned from find_passengers_per_flight() function in the descending order of number of passengers
    passenger_list = find_passengers_per_flight()
    for i in range(len(passenger_list)):
        for j in range (i+1, len(passenger_list)):
            if passenger_list[i]<passenger_list[j]:
                passenger_list[i],passenger_list[j] = passenger_list[j],passenger_list[i]
    
    return passenger_list


print(find_passengers_flight("AI"))
print(find_passengers_destination("LON"))
print(sort_passenger_list())