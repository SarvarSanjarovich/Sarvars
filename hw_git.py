    # work_1:
# def format_phone_number(phone: str) -> str:
#     x = []
#     for i in range(len(phone)):
#         if i == 4:
#             x.append(" (") 
#         elif i == 6:
#             x.append(") ")  
#         elif i == 9:
#             x.append("-") 
#         elif i == 11:
#             x.append("-") 
        
#         x.append(phone[i])
#     return "".join(x)
        

# number = input("enter: ")
# print(format_phone_number(number))

        # work_2:

# def calcluet(user1:set,user2:set) -> float:
    
#     x = user1.symmetric_difference(user2)
#     y = user1.union(user2)
#     foiz = (len(x)/len(y))*100
#     return foiz

# user1 = {"titanik","avatar","matrix","lola"}
# user2 = {"avatar","lola","6ogaini"}

# print(calcluet(user1,user2))


    # work_3:

# def group_by_average(nums: list[int]) -> dict:
#     F = {
#         "Small": [],
#         "Large": []}
#     x = sum(nums)
#     y = len(nums)
#     average =  x/y
#     for i in nums:
#         if i < average:
#             F["Small"].append(i)
#         elif i > average:
#             F["Large"].append(i)
#     return F
# lst = [1,2,3,4,5,6,7,8]
# print(group_by_average(lst))

#    work_4:
# import json

# from tabulate import  tabulate


# with open("weather.json" , "r", encoding="utf-8") as file:
#     files = json.load(file)
# m = []
# print("Quyidagi shaharlar sayohat uchun qulay:")
# for city in files:
#     x = city["city"]
#     hum = city['humidity']
#     temp = city['temperature']
#     if 25 <= temp <= 32 and hum <= 40:
#         print(x)

# save = {
#     "hot" : [],
#     "Average" : [],
#     "cold" : []
# }
# for x in files:
#     temp = x["temperature"]
#     city = x["city"]
#     if  32 < temp:
#         save["hot"].append(city)
        
#     elif 27 < temp <= 32:
#         save['Average'].append(city)
#     elif temp < 27:
#         save["cold"].append(city)

# from tabulate import tabulate

# for key in save:
#     save[key] = save[key][:3]
# print(tabulate(save, headers="keys", tablefmt="fancy_grid"))
# i = 0
# print("\nNoqulay shaharlar\n")
# for x in files:
#     temp = x['temperature']
#     hum = x['humidity']
#     city = x['city']
#     if temp >= 33 and hum <= 35 :
#         print(f"{city}({temp}˚C, {hum}%)")
#         i +=1
#         if i == 3:
#             break

        
        
