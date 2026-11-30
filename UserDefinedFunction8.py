def BigBazar():
    print("Inside BigBazar")

    def amul():
        print("Inside Amul Icecream Parlour")

def main():
    BigBazar()       #allowed 
    amul()           #Nameerror its not defined
    BigBazar.amul()  #attribute error

   
if __name__ == "__main__":
    main()
