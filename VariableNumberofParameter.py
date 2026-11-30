def Display(*Data):  #power
    print(Data)
    print(type(Data))  #tuple:immutable

def main():
    Display(10,True,3.20,40,50)
   
if __name__ == "__main__":
    main()

