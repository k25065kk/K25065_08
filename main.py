from datetime import datetime
import random

from flask import Flask, render_template, request

app = Flask(__name__)


@app.route('/')
def index():
    return render_template('index.html')


@app.route('/janken')
def janken():
    return render_template('janken_form.html')


@app.route('/uranai')
def uranai():
    return render_template('uranai_form.html')

@app.route('/janken/play', methods=['POST'])
def janken_play():
    name = request.form.get('name')
    if not name:
        name = '名無しさん'

    hand = request.form.get('hand')
    is_settai = bool(request.form.get('is_settai'))

    if is_settai:
        # 未選択でもグーとして扱い、CPUは必ず負ける手を出す。
        if hand not in ('rock', 'scissor', 'paper'):
            hand = 'rock'
        cpu = {'rock': 'scissor', 'scissor': 'paper', 'paper': 'rock'}[hand]
    else:
        cpu = random.choice(['rock', 'scissor', 'paper'])

    if hand not in ('rock', 'scissor', 'paper'):
        result_message = '後出しはダメです。'
        is_win = False
    elif hand == cpu:
        result_message = 'あいこ'
        is_win = False
    elif (hand, cpu) in (('rock', 'scissor'), ('scissor', 'paper'), ('paper', 'rock')):
        result_message = f'{name}の勝ち'
        is_win = True
    else:
        result_message = f'{name}の負け'
        is_win = False

    return render_template(
        'janken_play.html', result_message=result_message, name=name,
        hand=hand, cpu=cpu, is_win=is_win,
    )


@app.route('/uranai')
def uranai():
    return render_template('uranai_form.html')


@app.route('/uranai/play', methods=['POST'])
def uranai_play():
    name = request.form.get('name', '').strip()
    birthday_str = request.form.get('birthday', '').strip()
    results_table = [5, 1, 3, 2, 4]
    messages = {
        5: '最高の一日になります！何事もうまくいくでしょう。',
        4: '良いことがありそうです。積極的に行動しましょう。',
        3: '平穏な一日です。いつも通りのペースを大切に。',
        2: '少し注意が必要な日です。忘れ物に気をつけましょう。',
        1: '今日は無理をせず、ゆっくり休むのが吉です。',
    }
    try:
        if not name:
            raise ValueError('名前が未入力です')
        birth_date = datetime.strptime(birthday_str, '%Y-%m-%d')
        today_int = int(datetime.now().strftime('%Y%m%d'))
        birth_int = int(birth_date.strftime('%Y%m%d'))
        diff = abs(today_int - birth_int)
        index = (diff * len(name)) % 5
        rank = results_table[index]
        message = messages[rank]
        input_error = False
    except (ValueError, TypeError):
        rank = 1
        message = '入力不備で占えませんでした'
        input_error = True

    return render_template(
        'uranai_play.html', name=name, birthday=birthday_str,
        rank=rank, message=message, input_error=input_error,
    )


if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8888, debug=True)
