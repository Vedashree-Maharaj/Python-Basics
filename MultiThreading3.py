import threading

def Display(No):
    print(f"Inside Display {No}:", threading.get_ident()) #childThread

def main():
    print("Inside main:", threading.get_ident()) 

    tobj = threading.Thread(target=Display, args=(11,)) #parentThread

    tobj.start()  

if __name__ == "__main__":
    main()