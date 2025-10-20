def main():
    num=int(input("Enter an integer: "))
    num=str(num)
    num2=""
    string=[]

    for i in range(len(num)):
        index=(i+1)*-1
        #print(index)
        string.append(num[index])

    for i in range(len(string)):
        num2+=str(string[i])
        #print(num2)
    
    num=int(num)

    #print(num)
    print(num2)

    print("Is this number a palindrome number?")

    try:
        if num==int(num2):
            print(True)
        else:
            print(False)
    except:
        print(False)


if __name__=="__main__":
    main()