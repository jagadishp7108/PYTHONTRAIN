raw_input = input("Enter Product IDs separated by commas: ")
unique_inputs = set(pid.strip() for pid in raw_input.split(","))
print("Unique IDs entered:", list(unique_inputs))