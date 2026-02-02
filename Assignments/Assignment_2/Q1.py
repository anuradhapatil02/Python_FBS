# Convert the time entered in hh,min and sec into seconds.
hr=int(input("Enter hours:"))
min=int(input("Enter minutes:"))
sec=int(input("Enter seconds:"))
total_seconds=(hr*3600+min*60+sec*1)
print(f'total seconds is {total_seconds}.')