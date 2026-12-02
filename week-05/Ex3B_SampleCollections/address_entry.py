#Maream Aldoori
#Data Analytics

contact_info = {
    'name': 'Mary',
    'address': '12 South Temple',
    'city': 'Salt Lake City',
    'state': 'Utah',
    'zip_code': '84120'
    }

print(
    f'{contact_info['name']}\n'
    f'{contact_info['address']}\n'
    f'{contact_info['city']}, {contact_info['state']}\n'
    f'{contact_info['zip_code']}'

)

# Removing name
contact_info.pop('name')
print(contact_info)

# New variable Full Name
full_name = {
    'first name': 'Mary',
    'last name': 'Ald'
    }

# Using update
full_name.update({'honorific': 'Ms.'})

print(full_name)

contact_info.update({'full_name': full_name})

print(
    f'{contact_info['full_name']['honorific']} {contact_info['full_name']['first name']} {contact_info['full_name']['last name']}\n'
    f'{contact_info['address']}\n'
    f'{contact_info['city']}, {contact_info['state']}\n'
    f'{contact_info['zip_code']}'
)