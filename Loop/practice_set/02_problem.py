# WAP to greet all the person names stored in a list 'l' and which starts with s
"""
l = [ram, supriya, shahjada, priya]
"""

l = ["ram", "supriya", "shahjada", "priya"]

for name in l:
    if(name.startswith("s")):
        print(f"hello {name}")