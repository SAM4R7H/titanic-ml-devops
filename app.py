import joblib
import pandas as pd
import matplotlib.pyplot as plt

model = joblib.load('model.pkl')

print("=" * 45)
print("       TITANIC SURVIVAL PREDICTOR")
print("=" * 45)

# Take input from user
pclass   = int(input("Ticket Class (1 = First, 2 = Second, 3 = Third): "))
sex      = input("Sex (male/female): ").strip().lower()
age      = float(input("Age: "))
sibsp    = int(input("Siblings/Spouses aboard: "))
parch    = int(input("Parents/Children aboard: "))
fare     = float(input("Fare paid: "))
embarked = input("Port of Embarkation (S / C / Q): ").strip().upper()

# Convert to numeric
sex_num      = 0 if sex == 'male' else 1
embarked_num = {'S': 0, 'C': 1, 'Q': 2}.get(embarked, 0)

passenger = pd.DataFrame([[pclass, sex_num, age, sibsp, parch, fare, embarked_num]],
                         columns=['Pclass', 'Sex', 'Age', 'SibSp', 'Parch', 'Fare', 'Embarked'])

prediction = model.predict(passenger)[0]
probability = model.predict_proba(passenger)[0]

print("\n" + "=" * 45)
if prediction == 1:
    print("  Prediction: Survived ✅")
else:
    print("  Prediction: Did Not Survive ❌")

print(f"  Survival Probability   : {probability[1]*100:.1f}%")
print(f"  Non-Survival Probability: {probability[0]*100:.1f}%")
print("=" * 45)

# Graph
labels = ['Did Not Survive', 'Survived']
colors = ['#e74c3c', '#2ecc71']
plt.figure(figsize=(6, 4))
bars = plt.bar(labels, probability * 100, color=colors, edgecolor='black', width=0.4)
plt.title('Survival Probability', fontsize=14, fontweight='bold')
plt.ylabel('Probability (%)')
plt.ylim(0, 120)

for bar, prob in zip(bars, probability * 100):
    plt.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 2,
             f'{prob:.1f}%', ha='center', fontsize=11, fontweight='bold')

plt.tight_layout()
plt.savefig('prediction_result.png', dpi=150)
plt.show()
print("Graph saved as prediction_result.png")

# source venv/bin/activate