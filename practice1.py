
# list of tuple
info = [
  ("alice", "math"),
  ("bob", "science"),
  ("alice", "science"),
  ("charlie", "math"),
  ("bob", "math"),
  ("alice", "english"),
  ("charle", "english"),
]

# list of all unique course
s = set()
for subj in info:
  s.add(subj[1])
print(s)

# list student enrolled in English

for name, course in info:
  if(course == "english"):
    print(name)

 # create dictionay (student, set of courses)

dict = {}

for name, course in info:
  if(dict.get(name) == None):
    dict.update({name: set()})
    dict[name].add(course)
  else:
      dict[name].add(course)

print(dict)
