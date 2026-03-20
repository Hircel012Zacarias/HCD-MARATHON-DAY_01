import pickle

print("STUDENT PERFORMANCE PREDICTOR")

# Load model
model = pickle.load(open("model.pkl", "rb"))

try:
    study = float(input("Study hours: "))
    sleep = float(input("Sleep hours: "))
    attendance = float(input("Attendance (%): "))
    screen = float(input("Screen time: "))
    extra = float(input("Extracurricular hours: "))

    result = model.predict([[study, sleep, attendance, screen, extra]])

    print("\nPredicted Performance:", round(result[0], 2))

    if result < 50:
        print("Low Performance")
    elif result < 75:
        print("Average Performance")
    else:
        print("High Performance")

except:
    print("Invalid input. Please enter numeric values.")