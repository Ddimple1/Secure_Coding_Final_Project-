"""
Description: sdf- assignment-2 of module-2 (topics include data type, mathematic operation and collection types)
Author:Dimple
Date:2024-09-18
"""

#SIMPLE DATA TYPES


1.
your_name = "Dimple"
print(f"value:{your_name} type:{type(your_name)}")

2.
you_have_valid_manitoba_driver_license = False
print(f"Value:{you_have_valid_manitoba_driver_license} type:{type(you_have_valid_manitoba_driver_license)}")


3.
current_year = "2024"
print(f"this year:{current_year} type:{type(current_year)}")


4.
current_year = 2024 + 1
print(f"next year:{current_year} type:{type(current_year)}")
















#CALCULATIONS
CURRENT_FEDERAL_GST_RATE = "0.05"

CURRENT_MANITOBA_PST_RATE = "0.07"
vehicle_purchasing_price = "60000.03" 

federal_gst_rate_for_vehicle = 60000.03 * 0.05

manitoba_pst_rate_for_vehicle = 60000.03 * 0.07

final_cost_of_the_vehicle_including_taxes = 60000.03 + (3000.00 + 4200.00)


print("Pre-tax value:  {vehicle_purchasing_price} Provincial Tax: {manitoba_pst_rate_for_vehicle} Federal Tax: {federal_gst_rate_for_vehicle} Total: {final_cost_of_the_vehicle_including_taxes}")
print(f" Pre-tax value: $ {vehicle_purchasing_price } Provincial Tax: $ {manitoba_pst_rate_for_vehicle:,.2f} Federal Tax: $ { federal_gst_rate_for_vehicle :,.2f} Total: $ {final_cost_of_the_vehicle_including_taxes}")







#LISTS
numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
print(f"datatype: {type(numbers)}")
print(numbers)
numbers.insert(5,"Dimple")
print(numbers)
numbers.remove(9)
print(numbers)

second_list = ["A", "B", "C"]
third_list = numbers + second_list
print(third_list)






#TUPLES
canadian_provinces = ("Alberta", "Manitoba", "Ontario", "Saskatchewan")
print(f"datatype:{type(canadian_provinces)}")
print(canadian_provinces)


#DICTIONARIES
canadian_coins = {"nickel":0.05,"dime":0.10, "quarter":0.25 }
print(f"datatype:{type(canadian_coins)}")
print(canadian_coins)
canadian_coins = {"nickel":5, "dime":10, "quarter":25}
print(canadian_coins)
canadian_coins["Loonie"] = 100
canadian_coins["Toonie"] = 200
print(canadian_coins)




#SETS
even_numbers = {2, 4, 6, 8, 10, 12, 14, 16, 18, 20}
print(f"datatype:{type(even_numbers)}")
print(even_numbers)
second_set = {5, 10, 15, 20 }
print(second_set)
third_set = {10, 20}
print(third_set)
fourth_set= second_set.intersection(even_numbers)
print(fourth_set)
fifth_set = even_numbers.difference(second_set)
print(fifth_set)
sixth_set = second_set.difference(even_numbers)
print(sixth_set)






