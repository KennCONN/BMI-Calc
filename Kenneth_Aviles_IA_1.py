#Problem 1

#Inputs
heightInches = float(input("Enter height (inches): "))
weightPounds = float(input("Enter weight (pounds): "))
weightKilograms = weightPounds * 0.453592
heightMeters = heightInches * 0.0254

#Processings
bmi = weightPounds / (heightInches ** 2) * 703
bmiM = weightKilograms / (heightMeters ** 2)

#Outputs
print("BMI in Imperial=", round(bmi,1))
print("BMI in Meters =", round(bmiM,1))

#Problem 2

#Inputs
time = float(input("Enter Duration (hours): "))
speed = float(input("Enter Speed (MPH): "))

#Processing

Distance = speed * time

#Output

print("Distance in Miles =", round(Distance,1))

#Shortest Distance Found was on Local Roads