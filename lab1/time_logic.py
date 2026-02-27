x=int(input('Write the second'))
Hours = x//3600
restttime = x%3600

Minutes = restttime//60
Seconds = restttime %60

seconds = int(restttime)
print (f"{x} Toplam saniye eşittir, {Hours} Saat,  {Minutes} ,Dakika, {Seconds} Saniye" )

