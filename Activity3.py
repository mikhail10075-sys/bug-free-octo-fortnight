country_code = {'India' : '0091', "Australia" : '0025', "Nepal": "00977" }
print("India, Australia, Nepal")
x= input("Enter a country's name whose code you would like to recieve: ")


print(country_code.get(x , 'Not Found'))   
