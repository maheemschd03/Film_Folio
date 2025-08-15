from flask import Flask, render_template, request
import requests

app = Flask(__name__)

@app.route('/', methods=['GET', 'POST'])
def homepage():
    movies_data = None
    if request.method == 'POST':
        movie_name = request.form['movie_name']
        if movie_name:
            api_key = 'd29b01b7'
            url = f"http://www.omdbapi.com/?apikey={api_key}&s={movie_name}"
            response = requests.get(url)
            if response.status_code == 200:
                data = response.json()
                if data.get('Response') == 'True':
                    movies_data = [movie for movie in data.get('Search') if movie.get('Poster') != 'N/A']
    return render_template('homepage.html', movies=movies_data)

if __name__ == '__main__':
    app.run(debug=True)
