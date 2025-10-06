from flask import Flask, request, render_template
import keyboard  # pip install keyboard

app = Flask(__name__, template_folder='.')

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/press', methods=['POST'])
def press_keys():
    data = request.get_json()
    keys = data.get('keys', '')
    try:
        keyboard.write(keys)  # Simulate typing the input string
        return f"Faked '{keys}' like a goddamn legend. Check the active window!"
    except Exception as e:
        return f"Oops, shit broke: {str(e)}", 500

if __name__ == '__main__':
    print("Firing up key smasher at http://localhost:5000")
    print("Ctrl+C to yeet this shit.")
    app.run(debug=True, host='0.0.0.0', port=5000)  # Bind to all interfaces for Codespaces
