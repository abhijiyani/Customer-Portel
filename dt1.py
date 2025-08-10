def Add():
	print("\nAdd Your Customer Here\n")
	print("="*70)
	time = int(input("\nEnter the number of customer :"))


	for	x in range(time):
		idno = input("\n Customer Id no. :")
		name = input("\n Customer Name :")
		area = input("\n Customer Area :")
		mobile = input("\n Customer Mobile no :")


		file = open("add.txt","a")

		file.write(idno+"\t")
		file.write(name+"\t")
		file.write(area+"\t")
		file.write(mobile+"\n")


	print("\nCustomer is added in the system....")
	file.close()



def Delete():
	idno = input("Enter The Customer Remove Id  :")

	with  open("add.txt","r") as file:
		alldata = file.readlines()


	with open("add.txt","w") as file:
		for data in alldata :
			aidno = data.split("\t")

			if aidno[0]!= idno:
				file.writelines(data)

	print("\nCustomer Delete.........")


def Update():
	idno = input("Enter The Customer Id to Update :")
    
	with open("add.txt", "r") as file:
		alldata = file.readlines()

	with open("add.txt","w") as file:
		for data in alldata:
			aidno = data.split("\t")

			if aidno[0] == idno:
				name = input("\nUpdate Customer Name: ")
				area = input("\nUpdate Customer Area: ")
				mobile = input("\nUpdate Customer Mobile no: ")
            

				file.writelines("{}\t{}\t{}\t{}\n".format(aidno[0],name,area,mobile))
			else:
				file.writelines(data)
    
	print("\nCustomer Updated Successfull.......\n")


def Search():
	idno = input("Enter The Customer id no : ")


	with open("add.txt","r") as file:
		alldata = file.readlines()
		status = False


		for data in alldata:
			aidno = data.split("\t",1)



			if aidno[0] == idno:
				print("\n",data)
				status = True


		if status == False:
			print("\n sorry ! Customer Are Not Found....\n\n")



def Show():
	file = open("add.txt","r")
	print(file.read())
	file.close()
