"""
# sets
a=[10,20,30,30,50,60,90]
print(a)

a={10,20,30,30,50,60,90}
print(a)

# using for loop access element
p={10,20,30,40,50}
for i in p:
    print(i)

# using membership operator    
print(50 in p) 
print(100 in p) 


set1={"a","b","c","d","e"}
set2={10,20,30,40,50,60}
set3={80,"z","m",70,"c",30}
set1.add("m")

# add element
print(set1)
set1.add(100)

print(set2)
set2.add("j")

set3.add("l")
print(set3)

# add multipel element
set1.update([110,11,22,32])
print(set1)

set2.update(["q"])
print(set2)

set3.update([110,"n"])
print(set3)

# remove specific element
set1.remove("a")
print(set1)

# remove random element
set1.pop()
print(set1)

# clear all element
set1.clear()
print(set1)


# perform matmatical operations(union |,intersection&,diff-,symtric diff^)

a={1,2,3,4,5,6,7}
b={6,7,8,9,0}
print(a|b) # print(a.union(b))
print(a&b) # print(a.intersection(b))
print(a-b) # print(a.difference(b))
print(b-a) 
print(a^b) # print(a.symmertric_diff(b))


# subset,superset,jointset,disjoint set
a={1,2,3,4,5,6,7}
b={6,7,8,9,0}
c={1,2,3,4}
print(c.issubset(a))
print(a.issubset(c))
print(a.issuperset(c))
print(a.isdisjoint(c))


# frozen set (create immutable set)
fs=frozenset([1,2,3,4,5])
print(type(fs))
print(fs)
"""





















