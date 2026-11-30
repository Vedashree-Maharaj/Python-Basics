import threading

def Display():
    print("Inside Display:", threading.get_ident()) #childThread

def main():
    print("Inside main:", threading.get_ident()) 

    tobj = threading.Thread(target=Display) #parentThread

    tobj.start()  

if __name__ == "__main__":
    main()