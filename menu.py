ch=0
while(ch!=5):
    ch=int(input("""
                 1.Add 
                 2.Subtract 
                 3.Multiply 
                 4.Divide
                 5.Exit
                 Enter your choice:                 
                  """))
    match ch:
        case 1:
            pass
        case 2:
            pass
        case 3:
            pass
        case 4:
            pass
        case 5:
            print("thank you for visiting..")
        case others:
            print("invalid choice")
