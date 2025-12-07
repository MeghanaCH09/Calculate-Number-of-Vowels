from flask import Flask, render_template, request

app = Flask(__name__)

def count_vowels(text):
    vowels = "aeiou"
    count = 0
    text = text.lower()
    for letter in text.lower():
        if letter in vowels:
            count += 1
    return count

@app.route("/", methods=["GET", "POST"])
def vowel_counter():
    result = None

    if request.method == 'POST':
        user_text = request.form['input_text']
        result = count_vowels(user_text)

    return render_template('index.html', result=result)

if __name__ == "__main__":
    app.run(debug=True)