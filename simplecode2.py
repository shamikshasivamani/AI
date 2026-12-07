sentence=input("Enter a sentence:")
count=0
if sentence !="":
     count=1
     for ch in sentence:
        if ch==" ":
             count+=1 
print("Number of words:",count)