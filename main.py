from datetime import datetime
import random
from flask import Flask, render_template, request
app = Flask(__name__)
@app.route('/')
def index(): return render_template('index.html')
@app.route('/janken')
def janken(): return render_template('janken_form.html')
@app.route('/janken/play', methods=['POST'])
def janken_play():
    name = request.form.get('name') or '名無しさん'
    hand = request.form.get('hand')
    cpu = random.choice(['rock', 'scissor', 'paper'])
    if hand == cpu: result_message = 'あいこ'
    elif hand == 'rock': result_message = f'{name}の勝ち' if cpu == 'scissor' else f'{name}の負け'
    elif hand == 'scissor': result_message = f'{name}の勝ち' if cpu == 'paper' else f'{name}の負け'
    elif hand == 'paper': result_message = f'{name}の勝ち' if cpu == 'rock' else f'{name}の負け'
    else: result_message = '後出しはダメです。'
    return render_template('janken_play.html', result_message=result_message, name=name, hand=hand, cpu=cpu)
if __name__ == '__main__': app.run(host='0.0.0.0', port=8888, debug=True)
