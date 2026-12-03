person = {
    'first_name': 'John',
    'last_name': 'Doe',
    'age': 30
}
#constructor
# person2 = dict(first_name = 'sara', last_name = 'wiliams')
#get value
print(person['first_name'])
print(person.get('last_name'))

#add key,value
person['phone'] = '68462656526'

#get dict keys
print(person.keys())

#get dict items
print(person.items())
#copy dict
person2 = person.copy()
person2['city'] = 'Boston'
print(person2)

#remove item
del(person2['age'])
person2.pop('phone')
print(person2)

#clear
person2.clear()
print(person2)

#length
print(len(person))

#list
people = [
    {'name':'martha','age':30},
    {'name':'martin','age':32}
]
print(people[1]['name'])