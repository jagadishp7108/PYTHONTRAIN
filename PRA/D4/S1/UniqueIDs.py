product_ids = input('Enter the product ID: ') .split()

all_ids = set(product_ids)
duplicates = set()
# Find Duplicate
for id in product_ids:
    if product_ids.count(id)>1:
        duplicates.add(id)
lost_ids = all_ids-duplicates
print(lost_ids)