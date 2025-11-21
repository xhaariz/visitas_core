from flask import Flask, render_template, request, redirect, session, url_for

app = Flask(__name__)
app.secret_key = 'Esta es tu clave secreta!'

@app.route('/')
def index():
    # Inicializa visitas y reinicios si no existen
    if 'visitas' not in session:
        session['visitas'] = 0
    if 'reinicios' not in session:
        session['reinicios'] = 0
    session['visitas'] += 1
    return render_template("index.html", visitas=session['visitas'], reinicios=session['reinicios'])

@app.route('/aumentar2', methods=['POST'])
def aumentar2():
    if 'visitas' in session:
        session['visitas'] += 2
    else:
        session['visitas'] = 2
    return redirect('/')

@app.route('/reiniciar', methods=['POST'])
def reiniciar():
    session['visitas'] = 0
    if 'reinicios' in session:
        session['reinicios'] += 1
    else:
        session['reinicios'] = 1
    return redirect('/')

@app.route('/aumentar', methods=['POST'])
def aumentar():
    try:
        cantidad = int(request.form.get('cantidad', 1))
    except ValueError:
        cantidad = 1
    if 'visitas' in session:
        session['visitas'] += cantidad
    else:
        session['visitas'] = cantidad
    return redirect('/')

@app.route('/destruir_sesion')
def destruir_sesion():
    session.clear()
    return redirect('/')

if __name__ == "__main__":
    app.run(debug=True)