
# Write a program to calculate profit or loss.
sp=float(input('Enter Selling Price:'))
cp=float(input('Enter Cost Price:'))
if(sp>cp):
    profit=sp-cp
    print(f'Profit:Rs.{profit}')
elif(cp>sp):
    loss=cp-sp
    print(f'Loss:Rs.{loss}')
else:
    print("No Profit no Loss")

