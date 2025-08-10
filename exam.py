from dt1 import *



print("Welcome to Customer Portel")
print("="*70)
	

print("[1] All New Customer")
print("[2] Delete Customer")
print("[3] Update Customer")
print("[4] Search Customer")
print("[5] Show All Customer")
print("[6] Exit")

choice = input("\nEnter Your Customer Number :")


if choice =='1':
	Add()
	

elif choice =='2':
	Delete()
	

elif choice =='3':
	Update()
	

elif choice =='4':
	Search()

elif choice =='5':
	Show()
		

else :
	exit()

	

