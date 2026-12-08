print("1.masculine")
print("2.feminin")

gender=input("choisi 1 pour masculine et 2 pour feminin")
age= int(input("donnez moi ton age"))
if gender == "1":
   if age > 18 :
      print("majeur")
   else :
     print("mineur")
elif gender == "2":
       if age >21: 
          print("majeur")
       else: 
           print("mineur")
           