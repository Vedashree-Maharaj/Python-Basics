#Inner function/Nested function 
def BigBazar():
    print("Inside BigBazar")

    def amul():
        print("Inside Amul Icecream Parlour")
    
    amul()
    amul()

def main():
    BigBazar()       

   
if __name__ == "__main__":
    main()