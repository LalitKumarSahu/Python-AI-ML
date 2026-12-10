# dictionary - mutalble,unordered key unique, kev:val

info = {
  "name":"lalit",
  "cgpa":"8.2",
  "subject":["math", "science"],
  3.14:"PI"
}
print(info)
print(info["name"])

print(type(info))

# method

print(info.keys()) # return key
print(info.values()) # return val
print(info.items()) #return key val

dict_vals = list(info.values()) # dictonary to list typecast
print(dict_vals)
print(type(dict_vals))

print(info["cgpa"])
print(info.get("cgpa")) #if key does not exist return none

info.update({
  "city":"Delhi"
})

print(info)