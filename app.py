import joblib
import pandas as pd
import matplotlib
matplotlib.use('Agg')  # Non-interactive backend for server
import matplotlib.pyplot as plt
import io
import base64
from flask import Flask, render_template, request

app = Flask(__name__)
model = joblib.load('model.pkl')

def generate_chart(probability):
    labels = ['Did Not Survive', 'Survived']
    colors = ['#e74c3c', '#2ecc71']
    fig, ax = plt.subplots(figsize=(6, 4))
    bars = ax.bar(labels, probability * 100, color=colors, edgecolor='black', width=0.4)
    ax.set_title('Survival Probability', fontsize=14, fontweight='bold')
    ax.set_ylabel('Probability (%)')
    ax.set_ylim(0, 120)
    for bar, prob in zip(bars, probability * 100):
        ax.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 2,
                f'{prob:.1f}%', ha='center', fontsize=11, fontweight='bold')
    plt.tight_layout()

    # Convert chart to base64 image
    buf = io.BytesIO()
    plt.savefig(buf, format='png', dpi=150)
    buf.seek(0)
    chart = base64.b64encode(buf.read()).decode('utf-8')
    plt.close()
    return chart

@app.route('/', methods=['GET', 'POST'])
def index():
    result = None
    chart = None
    if request.method == 'POST':
        pclass   = int(request.form['pclass'])
        sex      = 0 if request.form['sex'] == 'male' else 1
        age      = float(request.form['age'])
        sibsp    = int(request.form['sibsp'])
        parch    = int(request.form['parch'])
        fare     = float(request.form['fare'])
        embarked = {'S': 0, 'C': 1, 'Q': 2}[request.form['embarked']]

        passenger = pd.DataFrame([[pclass, sex, age, sibsp, parch, fare, embarked]],
                                 columns=['Pclass', 'Sex', 'Age', 'SibSp', 'Parch', 'Fare', 'Embarked'])

        prediction = model.predict(passenger)[0]
        probability = model.predict_proba(passenger)[0]
        chart = generate_chart(probability)

        result = {
            'survived': bool(prediction),
            'survival_prob': f"{probability[1]*100:.1f}",
            'death_prob': f"{probability[0]*100:.1f}",
        }

    return render_template('index.html', result=result, chart=chart, form=request.form if request.method == 'POST' else None)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)