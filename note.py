

note = float(input("donnez moi votre note :"))
if note>20 or note<0:
    print('erreur')
elif note > 5 and note <= 10 :
   print("mn ")
elif note > 10 and note <= 16 :
   print("bien  ")
elif note > 16 and note <= 20 :
   print("tres bien  ")
else:
    print("redoublont")