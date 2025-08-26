from flask import Flask, jsonify, render_template
import csv

app = Flask(__name__)

@app.route('/api/teams')
def get_teams():
    teams = []
    with open('team_data.csv', newline='', encoding='utf-8') as csvfile:
        reader = csv.DictReader(csvfile)
        for row in reader:
            teams.append(row)
    return jsonify(teams)

@app.route('/')
def index():
    return render_template('index.html')

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
