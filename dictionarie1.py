# dic={
#     "Roni":"Contai",
#     "Adish":"Kolkata"
# }
# print(dic["Roni"])
# dict={"name":"Roni","age":"21","City":"contai"}
# print(dict)
# print(dict["City"]) #for return an error
# print(dict.get("City")) #for return null value
# for  key in dict:
#     print(dict[key])

dict={"name":"Roni","age":21,"City":"contai"}
print(dict)
dict.update({"name":"Moni"})
print(dict)
dict.update({"age":23})
print(dict)
dict.update({"skill":"python"})
print(dict)
dict.pop("name")
print(dict) 