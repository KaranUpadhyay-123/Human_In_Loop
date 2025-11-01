from flask import Flask, render_template, request, redirect, url_for
import json, os

app = Flask(__name__)

REQUESTS_FILE = os.path.join(os.path.dirname(__file__), '../data/requests.json')
KNOWLEDGE_FILE = os.path.join(os.path.dirname(__file__), '../data/knowledge_base.json')


def ensure_files_exist():
    os.makedirs(os.path.dirname(REQUESTS_FILE), exist_ok=True)

    if not os.path.exists(REQUESTS_FILE):
        with open(REQUESTS_FILE, 'w') as f:
            json.dump([], f)

    if not os.path.exists(KNOWLEDGE_FILE):
        with open(KNOWLEDGE_FILE, 'w') as f:
            json.dump({}, f)

@app.route('/')
def home():
    ensure_files_exist()

    with open(REQUESTS_FILE) as f:
        data = json.load(f)

    pending = [r for r in data if r['status'] == 'Pending']
    resolved = [r for r in data if r['status'] == 'Resolved']

    return render_template('dashboard.html', pending=pending, resolved=resolved)


@app.route('/respond/<id>', methods=['POST'])
def respond(id):
    answer = request.form['answer']
    ensure_files_exist()

    with open(REQUESTS_FILE, 'r+') as f:
        data = json.load(f)
        for req in data:
            if req['id'] == id:
                req['status'] = 'Resolved'
                req['supervisor_answer'] = answer
                update_knowledge_base(req['question'], answer)
        f.seek(0)
        json.dump(data, f, indent=4)
        f.truncate()

    print(f"✅ AI learned new answer: {answer}")
    return redirect(url_for('home'))


@app.route('/delete/<id>', methods=['POST'])
def delete_request(id):
    ensure_files_exist()

    with open(REQUESTS_FILE, 'r+') as f:
        data = json.load(f)
        new_data = [r for r in data if r['id'] != id]
        f.seek(0)
        f.truncate()
        json.dump(new_data, f, indent=4)

    print(f"🗑️ Deleted request {id}")
    return redirect(url_for('home'))


def update_knowledge_base(question, answer):
    ensure_files_exist()

    with open(KNOWLEDGE_FILE, 'r+') as f:
        data = json.load(f)
        data[question] = answer
        f.seek(0)
        json.dump(data, f, indent=4)
        f.truncate()


if __name__ == "__main__":
    app.run(debug=True)
