

number = int(input("กรุณาใส่ตัวเลข: "))

if number % 2 == 0:
    print(f"{number} เป็นเลขคู่")      

else:
    print(f"{number} เป็นเลขคี่")

while True:
    choice = input("คุณต้องการตรวจสอบเลขอีกครั้งหรือไม่? (y/n): ").lower()
    
    if choice == 'y':
        number = int(input("กรุณาใส่ตัวเลข: "))
        
        if number % 2 == 0:
            print(f"{number} เป็นเลขคู่")      
        else:
            print(f"{number} เป็นเลขคี่")
    
    elif choice == 'n':
        print("ขอบคุณที่ใช้โปรแกรม!")
        break
    
    else:
        print("กรุณาใส่ 'y' หรือ 'n' เท่านั้น.")