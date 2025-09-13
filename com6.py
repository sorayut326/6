# 1. ฟังก์ชันบวกเลข 2 ตัว
def add_numbers(a, b):
    return a + b

# 2. ฟังก์ชันยกกำลังสอง
def square(a):
    return a ** 2

# 3. ฟังก์ชันรับเลขเดือนแล้วแสดงชื่อเดือน
def get_month_name(month_num):
    months = [
        "January", "February", "March", "April", "May", "June",
        "July", "August", "September", "October", "November", "December"
    ]
    if 1 <= month_num <= 12:
        return months[month_num - 1]
    else:
        return "Invalid month"

# 4. ฟังก์ชันต่อสายอักขระ 3 สาย
def concat_strings(str1, str2, str3):
    return str1 + str2 + str3

# 5. ฟังก์ชันลดราคาสินค้า
def discounted_price(price, discount):
    return price - (price * discount / 100)


# ========== โปรแกรมหลัก ==========
while True:
    print("\n=== เมนูฟังก์ชัน ===")
    print("1. บวกเลข 2 ตัว")
    print("2. ยกกำลังสอง")
    print("3. แปลงเลขเดือนเป็นชื่อเดือน")
    print("4. ต่อสายอักขระ 3 สาย")
    print("5. คำนวณราคาหลังลดราคา")
    print("0. ออกจากโปรแกรม")

    choice = input("เลือกเมนู (0-5): ")

    if choice == "1":
        a = float(input("กรอกตัวเลข a: "))
        b = float(input("กรอกตัวเลข b: "))
        print("ผลลัพธ์ =", add_numbers(a, b))

    elif choice == "2":
        a = float(input("กรอกตัวเลข: "))
        print("ผลลัพธ์ =", square(a))

    elif choice == "3":
        m = int(input("กรอกเลขเดือน (1-12): "))
        print("เดือนคือ:", get_month_name(m))

    elif choice == "4":
        s1 = input("กรอกข้อความแรก: ")
        s2 = input("กรอกข้อความที่สอง: ")
        s3 = input("กรอกข้อความที่สาม: ")
        print("ข้อความที่ได้ =", concat_strings(s1, s2, s3))

    elif choice == "5":
        price = float(input("กรอกราคาสินค้า: "))
        discount = float(input("กรอกส่วนลด (%): "))
        print("ราคาหลังลด =", discounted_price(price, discount))

    elif choice == "0":
