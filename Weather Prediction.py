
weather = (1, 0, 0, 0, 1, 1, 0)

rainy = sum(1 for w in weather if w == 1)
sunny = sum(1 for w in weather if w == 0)

print("Rainy days:", rainy)
print("Sunny days:", sunny)

if rainy > sunny:
    print("Prediction: More likely to be Rainy ☔")
elif sunny > rainy:
    print("Prediction: More likely to be Sunny ☀️")
else:
    print("Prediction: You'll experience a balanced weather 🙂")
