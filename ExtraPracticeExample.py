#print 3rd largest number using list 
list = [ 4,2,9,6,8,10]

list.sort(reverse=True)
print("third largest number is:",list[2])

#print 3rd largest number by user defined 8 numbers
list = []
n = 8

for i in range(n):
    element = int(input("Enter element:"))
    list.append(element)
    list.sort(reverse = True)
print("third largest number is:", list[2])

#print 3rd largest number of 8 user defined numbers without using sort

# Pattern printing example 1
def display(row,col):
    for i in range(1,row+1):
        for j in range(1,col+1):
            if i == 1:
                print("*", end=" ")
            elif i == 2:
                print("+", end=" ")
            elif i == 3:
                print("-", end=" ")
            elif i == 4:
                print("&", end=" ")
        print()

def main():
    Value1=int(input("Enter number of rows:"))
    Value2=int(input("Enter number of colunms:"))

    display(Value1,Value2)
    

if __name__ == "__main__":
    main()