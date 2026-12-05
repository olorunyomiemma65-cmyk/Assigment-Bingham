empty_list = []
shopping_list = ["rice","Garri","Milk","Bread"]
empty_list.append("Eggs")
shopping_list.append("Butter")

for item in shopping_list:
    print(item)
    if item == "milk":
     print("found it")
     
    #  shopping_list.remove(item)
    
hausa_dictionary ={
    "zo" : "come",
    "je" : "go",
    "ci" : "eat"
}
for word in hausa_dictionary:
    print(word)
word = input ("Enter a word:")
if word not in hausa_dictionary:
    print("Hell no")