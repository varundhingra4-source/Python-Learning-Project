# a="Varun"
# b=33
# print(a)
# print(b)
# print(a,b)
# print(a+str(b))  # string concatenation. str() function se integer ko string me convert kar sakte hai.  
# print(f"My name is {a} and my age is {b}.")  # f-string formatting. {} ke andar variable name likh kar uska value print kar sakte hai.

# String Methods:
# text = "hello world"
# print(text.upper())  # string ko uppercase me convert kar deta hai.
# print(text.lower())  # string ko lowercase me convert kar deta hai.
# print(text.capitalize())  # string ke first character ko uppercase me convert kar deta hai.
# print(text.title())  # string ke har word ke first character ko uppercase me convert kar deta
# print(text.strip())  # string ke starting aur ending me jo spaces hote hai unko remove kar deta hai.
# print(text.replace("o", "a"))  # string me jo character replace karna hai usko specify karna hota hai.
# print(text.split())  # string ko list me convert kar deta hai. by default space ke basis par split karta hai. agar kisi aur character ke basis par split karna hai to usko specify karna hota hai.
# print(text.find("o"))  # string me jo character find karna hai uska index
# print(text.count("o"))  # string me jo character count karna hai uska count

# String Formatting:

# String Manipulation:

# Indexing Example:
a="Varun"
b=33
print(a)
print(b)
print(a,b)
print(a+str(b)) 
print(f"My name is {a} and my age is {b}.")
for i in a:
    print(i, end=" ")  # end parameter se print function ke baad new line nahi aata hai. uske badle space aata hai.
print("") # new line ke liye print function ka use kar sakte hai.
print(a[2]) # string ke index se character access kar sakte hai. index 0 se start hota hai.
print(a[1:4]) # string ke index se substring access kar sakte hai. index 0 se start hota hai. end index exclusive hota hai.
print(a[::-1]) # string ko reverse kar sakte hai. step -1 se reverse hota hai.
print(len(a)) # string ke length ko find kar sakte hai. len() function se string ke length ko find kar sakte hai.
