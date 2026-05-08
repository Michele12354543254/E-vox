# -------------------------------------------------
# 🧪 CONNESSIONE DB DI TEST (DEBUG)
# -------------------------------------------------
# Usare SOLO per verificare problemi di variabili d'ambiente
#
# with psycopg2.connect(   
#     database="NOME_DATABASE",
#     user="postgres",
#     password="PASSWORD_REALE"
# ) as conn:
#     pass
#-------------------------------------------------
# 🟢 CONNESSIONE DB PER PRODUZIONE
# -------------------------------------------------
# with psycopg2.connect(
#    host= os.getenv("DB_HOST", "localhost"),
#    database=os.getenv("DB_NAME"),
#    user=os.getenv("DB_USER"),
#    password=os.getenv("DB_PASSWORD")
# )


from flask import Flask, render_template, request, redirect, url_for, flash, session, jsonify
from threading import Thread
import psycopg2
from datetime import datetime, time, date, timedelta
from flask_mail import Mail, Message
from itsdangerous import URLSafeTimedSerializer
from werkzeug.security import generate_password_hash, check_password_hash
import markdown2
import os
from flask_talisman import Talisman
from flask_limiter import Limiter 
from flask_limiter.util import get_remote_address #le ultime due righe di codice importano una libreria per prevenire attacchi di brute force

app = Flask(__name__)
limiter = Limiter (
    key_func = get_remote_address, #usa l'indirizzo IP come chiave per limitare
    default_limits = ["200 per day", "50 per hour"]
)
Talisman(app)
app.secret_key = os.getenv("FLASK_SECRET_KEY", "default_secret_key_per_sviluppo")

app.permanent_session_lifetime = timedelta(minutes = 30) #imposto un timeout di 30 minuti dopo il quale la sessione si chiude 
app.config.update(
    SESSION_COOKIE_SECURE=True, #cookie solo su HTTPS
    SESSION_COOKIE_HTTPONLY=True, #cookie non accessibile da js
    SESSION_COOKIE_SAMESITE='Lax' #Protezione CSFR base
)
# Configurazione server mail
app.config['MAIL_SERVER'] = 'smtp.gmail.com'
app.config['MAIL_PORT'] = 587
app.config['MAIL_USE_TLS'] = True
app.config['MAIL_USERNAME'] = 'buccolieriaida@gmail.com'   
app.config['MAIL_PASSWORD'] = os.getenv("MAIL_PASSWORD")

mail = Mail(app)
s = URLSafeTimedSerializer(app.secret_key)

# Funzione per prendere i candidati
def getitems():
    with psycopg2.connect(
        host="localhost",
        database="database",
        user="postgres",
        password="Scuola123"
    ) as conn:
        with conn.cursor() as cursor:
            cursor.execute('SELECT "NAME", "PROGRAM","lista" FROM public."CANDIDATES"')
            items = cursor.fetchall()
    return items

def getliste():
    with psycopg2.connect(
        host="localhost",
        database="database",
        user="postgres",
        password="Scuola123"
    ) as conn:
        with conn.cursor() as cursor:
            cursor.execute('SELECT id_lista, nome_lista FROM public."LISTE"')
            liste = cursor.fetchall()
        return liste

def num_votes():
    with psycopg2.connect(
        host="localhost",
        database="database",
        user="postgres",
        password="Scuola123"
    ) as conn:
        with conn.cursor() as cursor:
            cursor.execute('SELECT vote FROM public."USERS"')
            num_votes = cursor.fetchall()
        return num_votes


def show_results():
    risultati = []
    rappresentanti = []
    candidati_selezionati = set()

    with psycopg2.connect(
        host="localhost",
        database="database",
        user="postgres",
        password="Scuola123"
    ) as conn:
        with conn.cursor() as cursor:
            cursor.execute('''
    SELECT "LIST", COUNT(DISTINCT "USER_ID") 
    FROM public."VOTES" 
    GROUP BY "LIST" 
    ORDER BY COUNT(DISTINCT "USER_ID") DESC
''')

            voti = cursor.fetchall()

            cursor.execute('SELECT "LIST", "CANDIDATE", COUNT(*) AS voti FROM public."VOTES" GROUP BY "LIST", "CANDIDATE" ORDER BY "LIST", voti DESC')
            candidati = cursor.fetchall()

    for lista, count in voti:
        for i in range(1, 5):
            risultati.append((lista, count / i))

    risultati_ordinati = sorted(risultati, key=lambda x: x[1], reverse=True)
    prime_4 = risultati_ordinati[:4]

    for lista_div, _ in prime_4:
        for l, candidate, voti_candidate in candidati:
            if l == lista_div and candidate not in candidati_selezionati:
                rappresentanti.append((l, candidate, voti_candidate))
                candidati_selezionati.add(candidate)
                break

    return rappresentanti


# Homepage del sito
@app.route('/', methods=['GET', 'POST'])
def pagina_iniziale():
    return render_template('homepage.html')


# registrazione/login
@app.route('/index', methods=['GET', 'POST'])
def homepage():
    if request.method == 'POST':
        form_type = request.form.get('form_type')

        if form_type == 'registration':
            email = request.form.get('email')
            nome = request.form.get('nome')
            password = request.form.get('password')
            hashed_password = generate_password_hash(password, method='scrypt')

            if "@desanctisgalilei.it" in email:
                try:
                    with psycopg2.connect(
                        host="localhost",
                        database="database",
                        user="postgres",
                        password="Scuola123"
                        
                    ) as conn:
                        with conn.cursor() as cursor:
                            # Controllo se email o username esistono già
                            cursor.execute(
                                'SELECT 1 FROM public."USERS" WHERE email = %s OR username = %s',
                                (email, nome)
                            )
                            exists = cursor.fetchone()
                            if exists:
                                flash('Email o username già registrati.', 'errore')
                                return redirect(url_for('homepage'))

                            cursor.execute(
                                'INSERT INTO public."USERS" (email, username, password, confermato) VALUES (%s, %s, %s, 0)',
                                (email, nome, hashed_password)
                            )

                    token = s.dumps(email, salt='email.confirm')
                    link = url_for('conferma_email', token=token, _external=True)

                    msg = Message(
                        'Conferma il tuo indirizzo email',
                        sender='buccolieriaida@gmail.com',
                        recipients=[email]
                    )
                    msg.body = f'Per confermare il tuo indirizzo email, clicca sul link in basso, se non confermi la mail non potrai accedere al sito e votare. {link}'
                    mail.send(msg)

                    flash("Un'email di conferma è stata inviata, clicca sulla mail per confermare il tuo account", 'info')
                    return redirect(url_for('homepage'))
                    

                except Exception as e:
                    print(f"Errore durante la registrazione: {e}")
                    flash('Si è verificato un errore durante la registrazione. Riprova più tardi.', 'errore')

            else:
                flash('Email non valida, devi usare la mail istituzionale', 'errore')

        elif form_type == 'login':
            username = request.form.get('login_nome')
            password = request.form.get('login_password')

            with psycopg2.connect(
                host="localhost",
                database="database",
                user="postgres",
                password="Scuola123"
            ) as conn:
                with conn.cursor() as cursor:
                    cursor.execute('SELECT password, confermato FROM public."USERS" WHERE username = %s', (username,))
                    user = cursor.fetchone()

            if user and check_password_hash(user[0], password):
                if user[1] == 1:
                    session['username'] = username
                    session.permanent = True #attivo la sessione di 30 minuti
                    flash('Login effettuato con successo!', 'successo')
                    return redirect(url_for('candidates'))
                else:
                    flash('Email non confermata.', 'errore')
            else:
                flash('Username o password errati.', 'errore')

    return render_template('index.html')


@app.route('/conferma_email/<token>', methods=['GET'])
def conferma_email(token):
    try:
        email = s.loads(token, salt='email.confirm', max_age=3600)
    except:
        flash('Link scaduto o non valido.', 'errore')
        return redirect(url_for('homepage'))

    with psycopg2.connect(
        host="localhost",
        database="database",
        user="postgres",
        password="Scuola123"
    ) as conn:
        with conn.cursor() as cursor:
            cursor.execute('UPDATE public."USERS" SET confermato = 1 WHERE email = %s', (email,))

    flash('Email confermata con successo!', 'successo')
    return redirect(url_for('homepage'))


@app.route('/candidati', methods=['GET', 'POST'])
@limiter.limit("1 per 2 minutes", methods=["POST"])
def candidates():
    if 'username' not in session:
        flash('Devi fare il login per votare', 'errore')
        return redirect(url_for('homepage'))

    username = session['username']
    elementi = getitems()
    liste = getliste()
    tempo = False

    ora_corrente = datetime.now().time()
    inizio_voto = time(8, 0)
    fine_voto = time(16, 45)
    giorno_voto = date(2026, 4, 17)

    if not (inizio_voto <= ora_corrente <= fine_voto and date.today() == giorno_voto):
        tempo = True

    if request.method == 'POST':
        if tempo:
            flash(f'Il voto è aperto solo il {giorno_voto} dalle {inizio_voto} alle {fine_voto}', 'time')
        else:
            liste_scelte = request.form.getlist('lista')
            candidati_scelti = request.form.getlist('candidato')

            if len(liste_scelte) != 1:
                flash('Seleziona una sola lista.', 'errore')
            else:
                lista_scelta_id = liste_scelte[0]
                candidati_validi = [nome for nome, _, lista in elementi if str(lista) == str(lista_scelta_id)]

                if not all(c in candidati_validi for c in candidati_scelti):
                    flash('Candidati non appartenenti alla lista scelta', 'errore')
                elif len(candidati_scelti) > 2:
                    flash('Puoi votare al massimo due candidati.', 'errore')
                else:
                    try:
                        with psycopg2.connect(
                            host="localhost",
                            database="database",
                            user="postgres",
                            password="Scuola123"
                        ) as conn:
                            with conn.cursor() as cursor:
                                cursor.execute("SET TRANSACTION ISOLATION LEVEL SERIALIZABLE;")

                                cursor.execute('SELECT vote FROM public."USERS" WHERE username=%s FOR UPDATE;', (username,))
                                voto_utente = cursor.fetchone()[0]

                                if voto_utente != 0:
                                    flash('Hai già votato.', 'errore')
                                    return redirect(url_for('candidates'))

                                cursor.execute('SELECT id FROM public."USERS" WHERE username=%s', (username,))
                                user_id = cursor.fetchone()[0]

                                for candidato in candidati_scelti:
                                    cursor.execute(
                                        'INSERT INTO public."VOTES" ("LIST", "CANDIDATE", "USER_ID") VALUES (%s, %s, %s)',
                                        (lista_scelta_id, candidato, user_id)
                                    )

                                cursor.execute('UPDATE public."USERS" SET vote = 1 WHERE username=%s', (username,))

                            conn.commit()
                        flash('Voto registrato con successo!', 'successo')
                        return redirect(url_for('risultati'))

                    except psycopg2.errors.SerializationFailure:
                        conn.rollback()
                        flash('Errore di concorrenza, riprova.', 'errore')

                    except psycopg2.errors.UniqueViolation:
                        conn.rollback()
                        flash('Hai già votato questo candidato.', 'errore')

    return render_template('candidati.html', elementi=elementi, liste=liste, tempo=tempo)


@app.route('/candidato', methods=['GET'])
def candidato():
    nome = request.args.get('nome')
    programma = request.args.get('programma')
    foto = nome.split()[0].upper()

    if not nome or not programma:
        flash('Candidato non trovato.', 'errore')
        return redirect(url_for('candidates'))

    programma_html = markdown2.markdown(programma)
    return render_template('candidato.html', nome=nome, programma=programma_html, foto=foto)


@app.route('/risultati', methods=['GET'])
def risultati():
    # --- Controllo orario di chiusura del voto ---
    ora_corrente = datetime.now().time()
    giorno_corrente = date.today()
    inizio_voto = time(8, 0)
    fine_voto = time(16, 45)
    giorno_voto = date(2025, 12, 1)

    # Se è ancora il giorno del voto e non è passata la chiusura, blocca l'accesso
    if giorno_corrente < giorno_voto or (giorno_corrente == giorno_voto and ora_corrente <= fine_voto):
        flash("I risultati saranno visibili solo dopo la chiusura del seggio", 'errore')
        return redirect(url_for('homepage'))
    
    # --- Mostra i risultati ---
    rappresentanti = show_results()
    if not rappresentanti:
        flash('Nessun voto registrato.', 'info')
        return redirect(url_for('homepage'))

    nomi = [f"{candidato} ({lista})" for lista, candidato, voti in rappresentanti]
    voti = [voti for lista, candidato, voti in rappresentanti]

    return render_template('risultati.html', nomi=nomi, voti=voti)

@app.errorhandler(429)
def ratelimit_handler(e):
    return render_template('429.html'), 429



# -------------------------------------------------
# 🚀 AVVIO SERVER
# -------------------------------------------------
if __name__ == '__main__':

    # ==============================
    # 🟢 MODALITÀ SVILUPPO 
    # ==============================
    # Usa questa modalità per:
    # - sviluppo locale
    # - debug
    # - test rapidi
    #
    # Vantaggi:
    # - ricaricamento automatico
    # - debug dettagliato
    #
    # ⚠️ NON USARE IN PRODUZIONE
    #
    app.run(
        host='127.0.0.1',
        port=5000,
        debug=True
    )

    # ==============================
    # 🔴 MODALITÀ PRODUZIONE (Cloudflare / HTTPS)
    # ==============================
    # Usa questa modalità quando:
    # - sei dietro Cloudflare
    # - usi HTTPS
    # - vuoi maggiore stabilità
    #
    # Avvio con Waitress
    #from waitress import serve
    #serve(
    #    app,
    #    host='0.0.0.0',
    #    port=5000,
    #    threads=125
    #)
