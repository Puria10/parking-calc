#made by Puria Baharlou


import os

# تعرفه‌های پارکینگ
FREE_MINUTES = 15
FIRST_HOUR = 20_000
NEXT_HOUR = 15_000
DAILY_CAP = 150_000

# آمار خودروها
countOfAllCars = 0
countOfFreeCars = 0
totalIncome = 0
max_fee = -1
highestCarPlate = None

os.system("cls")

print("=" * 46)
print("     Welcome To Parking Calculator App")
print("=" * 46)

# دریافت پلاک خودروها تا زمان وارد کردن end
while True:
    userInputPlate = input("Enter the vehicle's license plate number: ")

    if userInputPlate == "end":
        break

    # بررسی خالی نبودن پلاک
    elif userInputPlate.strip() != "":
        
        # دریافت مدت زمان توقف خودرو
        while True:
            userInputMinOfCar = input(
                "Please enter how long the vehicle will be parked: "
            )

            # بررسی معتبر بودن مدت زمان توقف
            if userInputMinOfCar.isdecimal() and int(userInputMinOfCar) > 0:
                userInputMinOfCar = int(userInputMinOfCar)
                break

            else:
                print("Please enter a valid positive number.")

        # افزایش تعداد کل خودروها
        countOfAllCars += 1

        # محاسبه هزینه پارکینگ
        if userInputMinOfCar <= FREE_MINUTES:
            current_fee = 0
            countOfFreeCars += 1

        else:
            # تبدیل دقیقه به ساعت با گرد کردن به بالا
            hours = (userInputMinOfCar + 59) // 60

            if hours == 1:
                current_fee = FIRST_HOUR

            else:
                # محاسبه هزینه ساعت اول و ساعت‌های بعدی
                current_fee = FIRST_HOUR + (
                    (hours - 1) * NEXT_HOUR
                )

            # اعمال سقف هزینه روزانه
            if current_fee > DAILY_CAP:
                current_fee = DAILY_CAP

        # اضافه کردن هزینه خودرو به درآمد کل
        totalIncome += current_fee

        # پیدا کردن بیشترین هزینه پارکینگ
        if current_fee > max_fee:
            max_fee = current_fee
            highestCarPlate = userInputPlate

        # نمایش اطلاعات خودروی فعلی
        print(f"Plate: {userInputPlate}")
        print(f"Parking Duration: {userInputMinOfCar} Minutes")
        
        if current_fee == 0:
            input("Your Parking Is Free. Enjoy!")
        else:
            input(f"Your Parking Cost: {current_fee} IRT")

    else:
        print("Please enter a valid license plate number.")


# نمایش گزارش نهایی
os.system("cls")

print("=" * 46)
print("              Parking Result")
print("=" * 46)

if countOfAllCars == 0:
    print("No cars were recorded.")

else:
    print(f"Count Of All Cars: {countOfAllCars}")
    print(f"Count Of Free Cars: {countOfFreeCars}")
    print(f"Total Income: {totalIncome} IRT")

    print(f"Highest Parking Fee: {max_fee} IRT")
    print(f"Highest Fee Car Plate: {highestCarPlate}")

    # محاسبه میانگین درآمد با احتساب خودروهای رایگان
    avgWithFreeCars = totalIncome / countOfAllCars

    print(f"Average With Free Cars: {avgWithFreeCars:.2f} IRT")

    # محاسبه میانگین درآمد بدون احتساب خودروهای رایگان
    paidCars = countOfAllCars - countOfFreeCars

    if paidCars > 0:
        avgWithoutFreeCars = totalIncome / paidCars
        print(f"Average Without Free Cars: {avgWithoutFreeCars:.2f} IRT")

    else:
        print("Average Without Free Cars: N/A")

print("=" * 46)
