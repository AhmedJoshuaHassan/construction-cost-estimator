"""
Construction Cost Estimator

This program estimates the total construction cost
based on material, labour, equipment,
and transportation costs.

Author: Ahmed Joshua Hassan
"""

# function definition

def cement_cost(quantity, price):
	return quantity*price

def steel_cost(quantity, price):
	return quantity*price

def material_cost(cement,steel):
	return cement+steel

def project_cost(material, transport, labour, equipment):
	return material + transport + labour + equipment

def display_report():
	print("="*60)
	print(f"{'PROJECT COST ESTIMATION':^60}")
	print("="*60)

	print("")	#blank line

	print(f"Project Name: {project_name}")	

	print("")

	print(f"{'Cement Cost':25} {cement:15.2f} PLN")
	print(f"{'Steel Cost':25} {steel:15.2f} PLN")
	print(f"{'Material Cost':25} {material:15.2f} PLN")

	print(f"{'Labour Cost':25} {labor_cost:15.2f} PLN")
	print(f"{'Equipment Cost':25} {equip_cost:15.2f} PLN")
	print(f"{'Transportation Cost':25} {transport_cost:15.2f} PLN")

	print("")

	print("-"*60)
	print(f"{'TOTAL PROJECT COST':25} {project_estimate:15.2f} PLN")
	print("="*60)
	

# main program

try:
	project_name = input("Enter Project Name: ")

	num_cement_bag = float(input("Enter number of cement bag: "))

	price_per_bag = float(input("Enter price per cement bag: "))

	steel_quantity = float(input("Enter quanity of steel needed : "))

	price_per_steel_bar = float(input("Enter price per steel bar: "))

	labor_cost = float(input("Enter labour cost: "))

	equip_cost = float(input("Enter equipment cost: "))

	transport_cost = float(input("Enter transportation cost: "))

	# calling functions 

	cement = cement_cost(num_cement_bag, price_per_bag)

	steel = steel_cost(steel_quantity, price_per_steel_bar)

	material = material_cost(cement,steel)

	project_estimate = project_cost(material, transport_cost, labor_cost, equip_cost)

# display

	display_report()

except ValueError:
	print("Invalid Input: Enter numbers only")




