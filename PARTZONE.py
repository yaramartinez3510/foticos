from flask import Flask, render_template, request, redirect, url_for, flash
from flask_mysqldb import MySQL
from flask_login import LoginManager, login_user, logout_user, login_required, current_user
from config import config
from werkzeug.security import generate_password_hash
from models.entities.User import User
from models.ModelUser import ModelUser
from flask_mail import Mail, Message
from functools import wraps
from datetime import datetime
from flask import abort
from flask_weasyprint import HTML, render_pdf

PartzoneApp = Flask(__name__)
PartzoneApp.config.from_object(config['development'])
db = MySQL(PartzoneApp)
adminUsuario = LoginManager(PartzoneApp)
mail = Mail(PartzoneApp)

COLUMNAS_AUTOPARTE = "id_autoparte, id_tipo, nombre, marca, descripcion, precio, stock, imagen"

@adminUsuario.user_loader
def agregarUsuario(id):
    return ModelUser.get_by_id(db, id)

@PartzoneApp.route('/')
def home():
    return render_template('home.html')

@PartzoneApp.route('/signup', methods=['GET', 'POST'])
def signup():
    if request.method == 'POST':
        nombre = request.form['nombre']
        correo = request.form['correo']
        clave  = request.form['clave']
        claveCifrada = generate_password_hash(clave)
        regUsuario = db.connection.cursor()
        regUsuario.execute("INSERT INTO usuario (nombre, correo, clave) VALUES (%s, %s, %s)", (nombre, correo, claveCifrada))
        db.connection.commit()
        regUsuario.close()
        try:
            enviar_bienvenida(nombre, correo)
        except Exception as e:
            print(f"No se pudo enviar el correo: {e}")
        return redirect(url_for('home'))
    else:
        return render_template('home.html')

@PartzoneApp.route('/signin', methods=['GET', 'POST'])
def signin():
    if request.method == 'POST':
        usuario = User(0, None, request.form['correo'], request.form['clave'], None)
        usuarioAutenticado = ModelUser.signin(db, usuario)
        if usuarioAutenticado is not None:
            if usuarioAutenticado.clave:
                login_user(usuarioAutenticado)
                if usuarioAutenticado.perfil == 'A':
                    return redirect(url_for('home_admin'))
                else:
                    return redirect(url_for('home_user'))
            else:
                flash('Contraseña incorrecta')
                return redirect(url_for('home'))
        else:
            flash('Usuario inexistente')
            return redirect(url_for('home'))
    else:
        return render_template('home.html')

@PartzoneApp.route('/signout', methods=['GET', 'POST'])
def signout():
    logout_user()
    return redirect(url_for('home'))

@PartzoneApp.route('/home_admin', methods=['GET', 'POST'])
@login_required
def home_admin():
    if current_user.perfil == 'A':
        return render_template('home_admin.html')
    else:
        flash('No tiene permisos para acceder a esta página')
        return redirect(url_for('home'))

@PartzoneApp.route('/home_user', methods=['GET', 'POST'])
@login_required
def home_user():
    selAutoparte = db.connection.cursor()
    selAutoparte.execute(f"SELECT {COLUMNAS_AUTOPARTE} FROM autoparte")
    p = selAutoparte.fetchall()
    selAutoparte.close()
    return render_template('home_user.html', autopartes=p)

@PartzoneApp.route('/sUsuario', methods=['GET', 'POST'])
@login_required
def sUsuario():
    if current_user.perfil == 'A':
        selUsuario = db.connection.cursor()
        selUsuario.execute("SELECT id, nombre, correo, clave, perfil FROM usuario")
        u = selUsuario.fetchall()
        selUsuario.close()
        return render_template('usuarios.html', usuarios=u)
    else:
        flash('No tiene permisos para acceder a esta página')
        return redirect(url_for('home'))

@PartzoneApp.route('/iUsuario', methods=['GET', 'POST'])
@login_required
def iUsuario():
    if request.method == 'POST' and current_user.perfil == 'A':
        nombre = request.form['nombre']
        correo = request.form['correo']
        clave  = request.form['clave']
        claveCifrada = generate_password_hash(clave)
        perfil = request.form['perfil']
        regUsuario = db.connection.cursor()
        regUsuario.execute("INSERT INTO usuario (nombre, correo, clave, perfil) VALUES (%s, %s, %s, %s)", (nombre, correo, claveCifrada, perfil))
        db.connection.commit()
        regUsuario.close()
        flash('Usuario registrado correctamente')
        return redirect(url_for('sUsuario'))
    else:
        return redirect(url_for('home'))

@PartzoneApp.route('/uUsuario/<int:id>', methods=['GET', 'POST'])
@login_required
def uUsuario(id):
    if request.method == 'POST' and current_user.perfil == 'A':
        nombre = request.form['nombre']
        correo = request.form['correo']
        perfil = request.form['perfil']
        actUsuario = db.connection.cursor()
        actUsuario.execute("UPDATE usuario SET nombre=%s, correo=%s, perfil=%s WHERE id=%s", (nombre, correo, perfil, id))
        db.connection.commit()
        actUsuario.close()
        flash("Usuario actualizado exitosamente")
        return redirect(url_for('sUsuario'))
    else:
        return redirect(url_for('home'))

@PartzoneApp.route('/dUsuario/<int:id>', methods=['GET', 'POST'])
@login_required
def dUsuario(id):
    if request.method == 'POST' and current_user.perfil == 'A':
        delUsuario = db.connection.cursor()
        delUsuario.execute("DELETE FROM usuario WHERE id=%s", (id,))
        db.connection.commit()
        delUsuario.close()
        flash('Usuario eliminado correctamente')
        return redirect(url_for('sUsuario'))
    else:
        return redirect(url_for('home'))

@PartzoneApp.route('/sAutoparte', methods=['GET', 'POST'])
@login_required
def sAutoparte():
    if current_user.perfil == 'A':
        selectAutoparte = db.connection.cursor()
        selectAutoparte.execute(f"SELECT {COLUMNAS_AUTOPARTE} FROM autoparte")
        s = selectAutoparte.fetchall()
        selectAutoparte.close()
        return render_template('home_admin.html', autopartes=s)
    else:
        return redirect(url_for('home'))

@PartzoneApp.route('/catalogo')
def catalogo():
    selAutoparte = db.connection.cursor()
    selAutoparte.execute(f"SELECT {COLUMNAS_AUTOPARTE} FROM autoparte")
    s = selAutoparte.fetchall()
    selAutoparte.close()
    return render_template('autoparte.html', autopartes=s)

@PartzoneApp.route('/aAutoparte', methods=['GET', 'POST'])
@login_required
def aAutoparte():
    if request.method == 'POST' and current_user.perfil == 'A':
        id_tipo = request.form['id_tipo']
        nombre = request.form['nombre']
        marca = request.form['marca']
        descripcion = request.form['descripcion']
        precio = request.form['precio']
        stock = request.form['stock']
        imagen = request.form['imagen']

        regAutoparte = db.connection.cursor()
        regAutoparte.execute(
            "INSERT INTO autoparte (id_tipo, nombre, marca, descripcion, precio, stock, imagen) "
            "VALUES (%s, %s, %s, %s, %s, %s, %s)",
            (id_tipo, nombre, marca, descripcion, precio, stock, imagen)
        )
        db.connection.commit()
        regAutoparte.close()

        flash('Autoparte registrada correctamente')
        return redirect(url_for('sAutoparte'))
    else:
        flash('La autoparte no se ha registrado')
        return redirect(url_for('home'))

@PartzoneApp.route('/uAutoparte/<int:id>', methods=['POST'])
@login_required
def uAutoparte(id):
    if current_user.perfil != 'A':
        return redirect(url_for('home'))
    cur = db.connection.cursor()
    cur.execute("UPDATE autoparte SET id_tipo=%s, nombre=%s, marca=%s, descripcion=%s, "
                "precio=%s, stock=%s, imagen=%s WHERE id_autoparte=%s",
                (request.form['id_tipo'], request.form['nombre'], request.form['marca'],
                 request.form['descripcion'], request.form['precio'], request.form['stock'],
                 request.form['imagen'], id))
    db.connection.commit()
    cur.close()
    flash('Autoparte actualizada')
    return redirect(url_for('sAutoparte'))

@PartzoneApp.route('/dAutoparte/<int:id>', methods=['POST'])
@login_required
def dAutoparte(id):
    if current_user.perfil != 'A':
        return redirect(url_for('home'))
    cur = db.connection.cursor()
    cur.execute("DELETE FROM autoparte WHERE id_autoparte=%s", (id,))
    db.connection.commit()
    cur.close()
    flash('Autoparte eliminada')
    return redirect(url_for('sAutoparte'))

def enviar_bienvenida(nombre, correo):
    if not PartzoneApp.config.get('MAIL_USERNAME') or not PartzoneApp.config.get('MAIL_PASSWORD'):
        return
    msg = Message('¡Gracias por registrarte a Partzone!', recipients=[correo])
    msg.body = f"Hola {nombre}, gracias por registrarte en Partzone."
    msg.html = f"""
        <h2>¡Hola {nombre}!</h2>
        <p>Gracias por registrarte en <b>Partzone</b>.</p>
        <p>La pieza correcta, en la zona correcta.</p>
    """
    mail.send(msg)

def solo_admin(f):
    @wraps(f)
    @login_required
    def envoltura(*args, **kwargs):
        if current_user.perfil != 'A':
            abort(403)
        return f(*args, **kwargs)
    return envoltura

def datos_reporte(titulo, sql, columnas, ruta_pdf):
    cur = db.connection.cursor()
    cur.execute(sql)
    registros = cur.fetchall()
    cur.close()
    return {
        'proyecto': 'Partzone',
        'titulo': titulo,
        'fecha': datetime.now().strftime('%d/%m/%Y %H:%M'),
        'columnas': columnas,
        'registros': registros,
        'total': len(registros),
        'ruta_pdf': ruta_pdf,
    }

def datos_usuarios():
    return datos_reporte(
        'Reporte de usuarios',
        "SELECT id, nombre, correo, perfil FROM usuario ORDER BY nombre",
        ['ID', 'Nombre', 'Correo', 'Perfil'],
        'reporte_usuarios_pdf')

def datos_autopartes():
    return datos_reporte(
        'Reporte de autopartes',
        """SELECT a.id_autoparte, a.nombre, a.marca,
                  COALESCE(t.nombre, 'Sin tipo'),
                  a.precio, a.stock
           FROM autoparte a
           LEFT JOIN tipo_autoparte t ON t.id_tipo = a.id_tipo
           ORDER BY a.id_autoparte""",
        ['ID', 'Nombre', 'Marca', 'Tipo', 'Precio', 'Stock'],
        'reporte_autopartes_pdf')

def responder_pdf(datos, prefijo):
    html = render_template('reporte.html', pdf=True, **datos)
    nombre = f"{prefijo}_{datetime.now():%Y%m%d_%H%M}.pdf"
    descargar = request.args.get('descargar')
    return render_pdf(HTML(string=html), download_filename=nombre if descargar else None)

@PartzoneApp.route('/reporte/usuarios')
@solo_admin
def reporte_usuarios():
    return render_template('reporte.html', pdf=False, **datos_usuarios())

@PartzoneApp.route('/reporte/usuarios/pdf')
@solo_admin
def reporte_usuarios_pdf():
    return responder_pdf(datos_usuarios(), 'reporte_usuarios')

@PartzoneApp.route('/reporte/autopartes')
@solo_admin
def reporte_autopartes():
    return render_template('reporte.html', pdf=False, **datos_autopartes())

@PartzoneApp.route('/reporte/autopartes/pdf')
@solo_admin
def reporte_autopartes_pdf():
    return responder_pdf(datos_autopartes(), 'reporte_autopartes')

if __name__ == '__main__':
    PartzoneApp.run(debug=True, port=1408)


#---- profe paseme 😭😭😭