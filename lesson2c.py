# dictionary is a collection of key value pairs 
person={
"firstname":"john",
"lastname":"doe",
"age":"20",
"salary":5000,
"favourite_colors":["blue","green","yellow"]

}

print(person)

# accesing an item on the dictionary
print(person["age"])
print(person["salary"])
print(person["favourite_colors"])
print(person["firstname"])
print(person["lastname"])


# updating items on the dictionary 
person["age"]= 30
print(person)

person["salary"]= 20000
print(person) 
person["firstname"]= "Grace"
print(person)

# Adding an item on the dictionary
person["passport"]="ahk321"
print(person)

person["ID Number"]=315344
print(person)

# deliting an item from the dictionary
del person["lastname"]
print(person)


del person["age"]
print(person)

del person["firstname"]
print(person)

person["name"]="Grace Mwihaki"
print(person)


person["hobbies"]=['swimming','dancing','painting']
print(person)