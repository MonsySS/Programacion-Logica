from flask import Flask, render_template, request, redirect, url_for, session
from dominio2 import preguntas
from motor import siguiente_pregunta, opciones, evaluar

app = Flask(__name__)
app.secret_key = 'petadvisor_clave_secreta'


@app.route('/', methods=['GET', 'POST'])
def cuestionario():
    respuestas = session.get('respuestas', {})

    if request.method == 'POST':
        id_p = request.form['id_p']
        tipo = preguntas[id_p]['tipo']

        if tipo == 'multiple':
            respuestas[id_p] = request.form.getlist('respuesta')
        elif tipo == 'numero':
            respuestas[id_p] = float(request.form['respuesta'])
        else:
            respuestas[id_p] = request.form['respuesta']

        session['respuestas'] = respuestas
        return redirect(url_for('cuestionario'))

    id_p = siguiente_pregunta(respuestas)
    if id_p is None:
        resultados = evaluar(respuestas)
        return render_template('resultados.html', resultados=resultados, respuestas=respuestas)

    info = preguntas[id_p]
    lista_opciones = opciones(id_p, respuestas)
    return render_template(
        'pregunta.html', 
        id_p=id_p, info=info, 
        opciones=lista_opciones,
        hay_anterior=len(respuestas) > 0)


@app.route('/anterior')
def anterior():
    respuestas = session.get('respuestas', {})
    contestadas = [id_p for id_p in preguntas if id_p in respuestas]
    if contestadas:
        respuestas.pop(contestadas[-1], None)
        session['respuestas'] = respuestas
    return redirect(url_for('cuestionario'))

@app.route('/reiniciar')
def reiniciar():
    session.pop('respuestas', None)
    return redirect(url_for('cuestionario'))

if __name__ == '__main__':
    app.run(debug=True)