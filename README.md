# E-VOX

## Piattaforma di voto digitale per elezioni scolastiche moderne

E-VOX è una piattaforma di voto digitale sviluppata per modernizzare e semplificare i processi elettorali all’interno di scuole e organizzazioni.  
Il progetto nasce con l’obiettivo di sostituire i tradizionali sistemi di voto cartacei con una soluzione digitale sicura, efficiente, trasparente e accessibile.

Originariamente progettato per le elezioni dei rappresentanti degli studenti, E-VOX è stato testato durante reali sessioni di voto scolastiche, dimostrando come la tecnologia possa migliorare partecipazione, velocità e affidabilità nei processi democratici.

---

# Panoramica del progetto

Le tradizionali elezioni scolastiche spesso comportano:
- procedure manuali lunghe,
- schede cartacee,
- conteggio lento dei voti,
- difficoltà organizzative,
- e accessibilità limitata.

E-VOX risolve questi problemi attraverso un sistema di voto completamente web-based che permette agli utenti di:
- registrarsi e autenticarsi in modo sicuro,
- confermare la propria email istituzionale,
- votare digitalmente,
- gestire candidati e liste,
- conteggiare automaticamente i voti,
- e visualizzare i risultati finali in tempo reale.

La piattaforma è stata sviluppata con particolare attenzione a:
- cybersecurity,
- esperienza utente,
- scalabilità,
- e integrità elettorale.

---

# Funzionalità principali

## Sistema di autenticazione sicuro
- Registrazione utenti con password hashate
- Verifica tramite email istituzionale
- Gestione sessioni con timeout automatico
- Cookie sicuri e protezione HTTPS

## Sistema di voto digitale
- Un solo voto per utente
- Validazione di candidati e liste
- Prevenzione del voto duplicato
- Registrazione dei voti sicura tramite transazioni database

## Funzionalità di sicurezza
- Hashing password con `scrypt`
- Rate limiting contro attacchi brute-force
- Sicurezza HTTPS tramite Flask-Talisman
- Isolamento delle transazioni database
- Sessioni e cookie protetti

## Gestione elezioni
- Gestione candidati
- Supporto a liste elettorali
- Sessioni di voto limitate nel tempo
- Conteggio automatico dei voti

## Sistema risultati
- Calcolo automatico dei rappresentanti eletti
- Elaborazione voti in tempo reale
- Accesso ai risultati protetto fino alla chiusura delle votazioni

---

# Tecnologie utilizzate

## Backend
- Python
- Flask

## Database
- PostgreSQL
- Psycopg2

## Sicurezza
- Flask-Talisman
- Flask-Limiter
- Werkzeug Security

## Servizi aggiuntivi
- Flask-Mail
- Markdown2
- ItsDangerous

---

# Struttura del progetto

```
E-VOX/
│
├── static/
├── templates/
├── app.py
├── requirements.txt
└── README.md
```

---

# Come funziona

## Registrazione
Gli utenti creano un account utilizzando la propria email scolastica istituzionale.

## Verifica email
Viene inviata una mail di conferma per validare l’account prima di consentire l’accesso.

## Login
Gli utenti effettuano l’accesso tramite verifica sicura della password hashata.

## Votazione
Durante la finestra temporale ufficiale:
- gli utenti selezionano una lista elettorale,
- scelgono fino a due candidati,
- e inviano il proprio voto.

Il sistema garantisce:
- unicità del voto,
- coerenza tra candidati e lista,
- e integrità delle transazioni.

## Risultati
Dopo la chiusura delle elezioni, i risultati diventano visibili e i rappresentanti vengono calcolati automaticamente.

---

# Architettura di sicurezza

E-VOX implementa diversi livelli di sicurezza:

- Forzatura HTTPS
- Cookie di sessione sicuri
- Protezione contro brute-force
- Hashing delle password
- Transazioni database serializzate
- Verifica email
- Prevenzione voti duplicati

L’obiettivo è garantire:
- trasparenza,
- correttezza,
- affidabilità,
- e protezione dei dati degli elettori.

---

# Installazione

## Clonare il repository

```bash
git clone https://github.com/YOUR_USERNAME/E-vox.git
```

## Entrare nella cartella del progetto

```bash
cd E-vox
```

## Installare le dipendenze

```bash
pip install -r requirements.txt
```

## Configurare le variabili d’ambiente

Creare un file `.env` con:

```env
DB_HOST=localhost
DB_NAME=database
DB_USER=postgres
DB_PASSWORD=your_password

MAIL_PASSWORD=your_mail_password

FLASK_SECRET_KEY=your_secret_key
```

---

# Avvio del progetto

## Modalità sviluppo

```bash
python app.py
```

## Modalità produzione

Il progetto supporta il deploy tramite Waitress per ambienti di produzione.

---

# Impatto educativo e sociale

E-VOX non è stato sviluppato solo come esercizio tecnico, ma come un reale tentativo di migliorare la partecipazione democratica attraverso la tecnologia.

La piattaforma dimostra come l’ingegneria del software possa:
- semplificare processi organizzativi,
- migliorare l’accessibilità,
- ridurre errori umani,
- e incentivare la partecipazione degli studenti alla vita istituzionale.

---

# Miglioramenti futuri

Funzionalità future pianificate:
- dashboard amministratore,
- statistiche live,
- autenticazione tramite QR-code,
- verifica del voto basata su blockchain,
- integrazione con applicazioni mobile.

---

# Autore

Sviluppato da Michele Lomartire.

---

# Licenza

Questo progetto è stato realizzato a scopo educativo e dimostrativo.