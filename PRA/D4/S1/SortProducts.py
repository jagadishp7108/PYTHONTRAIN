'''product_catalog = [] 
print('Enter your products: ')
while True:
    name = input("Product Name: ").strip()
    if name.lower() == 'done':
        break
    price = int(input("Price for {name}: "))
    
    catalog.append([name, price])

sorted_by_name = sorted(catalog, key= lambda: x[0])
sorted_by_price = sorted(catalog, key= lambda: x[1])

print("\n=== SORTED BY NAME ===")
print("1. List of Pairs:", sorted_by_name)
print("2. Map (Dict):   ", dict(sorted_by_name))

print("\n=== SORTED BY PRICE ===")
print("1. List of Pairs:", sorted_by_price)
print("2. Map (Dict):   ", dict(sorted_by_price))'''

product= eval(input('Enter the dictionary:'))
choice = input('Key/Price')
def get_value(item):
    return item[1]

if choice=='Key':
    sorted_dict= dict(sorted(product.items()))
    print('Sorted Dictionary:',sorted_dict)
elif choice=='Price':
    sorted_dict=dict(sorted(product.items(),key=get_value))
    print(sorted_dict)
else:
    print('Invalid choice')    
