from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes
from telegram.constants import ParseMode

# -----------------------------
# Aufgabenliste
# -----------------------------
aufgaben = {
    "1": "Halt Stop (300P)\nBetätigt die Handbremse eines Autos\n*Das Auto muss fahren - keiner von euch darf am Steuer sitzen.*\n24h Zeit",
    "2": "EIN BLEIBENDER EINDRUCK (300P)\nScheiß in eine private Toilette.\n*Keine Restaurants, keine Einkaufsläden, kein Bahnhof oder Ähnliches.*\n**Nicht spülen = +500 Extrapunkte**\n4h Zeit",
    "3": "STAUBSAUGERVERTRETER (100P)\nKlopft einen Teppich aus. *Nicht aus unserem Haus*\n2h Zeit",
    "4": "EUER TIEFPUNKT (1000P)\nBringt euch zum Weinen.\n*Alle aus der Gruppe*\n*Zwiebeln dürfen nicht genutzt werden*\n20 min",
    "5": "LEGENDEN (800P)\nBrecht einen Weltrekord.\n*Alle Rekorde auf rekord-institut.org können gebrochen werden*\n16h Zeit",
    "6": "ALMAN (300P)\nFindet eine französische Person, die euch mindestens 3 Sätze auf Deutsch sagt.\n*100 extra Punkte bei Schimpfwort*\n8h Zeit",
    "7": "DADDY (300P)\nLasst euch von einer fremden Person füttern (z. B. Pommes, Eis, Weintraube)\n4h Zeit",
    "8": "Baguette Croissant (200P)\nSprecht mindestens 5 Sätze auf Französisch mit einer fremden Person\n8h Zeit",
    "9": "EXIT-STRATEGIE (1000P)\nLasst euch von einer Security rausschmeißen\n48h Zeit",
    "10": "VIER JAHRESZEITEN (400P)\nErstellt außergewöhnliche Bilder für einen Auto-Jahreskalender. 12 verschiedene Autos, zwei Personen müssen auf den Bildern zu sehen sein\n16h Zeit",
    "11": "STILLES ÖRTCHEN (800P)\nÜberzeugt eine fremde Person an einem ruhigen Ort zu schreien.\n*Mindestens 2 Sekunden lang, nicht allein*\n48h Zeit",
    "12": "KARTOFFELSACK (1500P)\nRasiert euch einen Cut in die Augenbraue.\n+500P Bonus, wenn ein anderes Team sich ebenfalls einen Cut macht\n12h Zeit",
    "13": "TINDER DATE (500P)\nKüsst euch auf einem Rettungsturm.\n+200 Extrapunkte bei Zungenkontakt min. 3 Sekunden\n48h Zeit",
    "14": "ANZEIGE IST RAUS! (900P)\nBietet bei Kleinanzeigen eine Dienstleistung an und lasst euch buchen.\nEndlos Zeit",
    "15": "ENKELTRICK (800P)\nLadet eine mindestens 75-jährige Dame zu Kaffee & Kuchen ein.\nSpezielle Tischgebet-Rezitation filmen oder Sprachnachricht\nEndlos Zeit",
    "16": "REGIEREN ODER VERLIEREN (350P)\nTrefft eine*n Bäckermeister*in und gewinnt Schnick Schnack Schnuck Best of 5\n24h Zeit",
    "17": "EIN HAUFEN ARBEIT (300P)\nFilmt ein Tier beim Kacken\n3h Zeit",
    "18": "Ok Garmin, Video speichern (500P)\nBetätigt eine Hupe eines fremden Fahrzeugs.\n+200 Extrapunkte, wenn min. 5 Sekunden gehalten\n6h Zeit",
    "19": "ELTERN HAFTEN FÜR IHRE KINDER (300P)\nLasst etwas explodieren. Bitte nicht verletzen.\n6h Zeit",
    "20": "Bolognese (600P)\nZieht mit mind. 5 fremden Personen in einer Polonaise durch einen öffentlichen Platz\n36h Zeit",
    "21": "Marco (300P)\nRuft eine öffentliche Stelle an und redet min. 3 Minuten mit der Person\n2h Zeit",
    "22": "Albtraum (200P)\nWeckt ein anderes Team mitten in der Nacht mit einer verrückten Aktion\n24h Zeit",
    "23": "Tauschrausch (500P)\nTauscht euch mit einer Büroklammer möglichst hoch. Wer das wertvollste hat gewinnt.\nEndlos Zeit",
    "24": "Schnorrer*in (300P)\nOrganisiert euch kostenlos etwas lokales zu Essen in einem Restaurant\n9h Zeit",
    "25": "PRANK (100P)\nTippt einer fremden Person von hinten auf die Schulter, ohne erwischt zu werden\n+100 Extrapunkte wenn es jeder aus eurem Team schafft\n8h Zeit",
    "26": "KOPF ODER ZAHL (200P)\nWerft eine Münze. Kopf = +200P, Zahl = –200P. Geht hierfür zu Steffen oder Leon\nSofort",
    "27": "LIVE KONZERT (400P)\nSingt ein Lied für die Gruppe. Mindestens 10 Personen müssen anwesend sein, Dauer min. 1 Minute\n12h Zeit"
}

# -----------------------------
# Regeln-Text
# -----------------------------
regeln_text = """
Wer gewinnt

Das Spiel dauert 100Stunden.
Teams in der Größe von drei Leuten, kann sich selber ausgesucht werden.
Die Aufgaben werden durch scannen eines QR-Codes gelesen, dadurch startet die Zeit auch automatisch für die Aufgabe. Schickt uns dennoch bitte eine Nachricht wenn ihr die Aufgabe gelesen habt.
Schickt uns Videos innerhalb des Zeitlimits vom Erfüllen der Aufgabe.
Jedes Team darf bis zu 3 Umschläge die ein Zeitlimit haben gleichzeitig öffnen. Von den Aufgaben die ohne Zeitlimit sind dürfen so viele offen sein wie ihr wollt.
Überlegt euch einen Teamnamen. 
Die Aufgaben müssen während der 100 Stunden geheim gehalten werden. 
Bei nicht-erfüllen der Aufgabe bekommt ihr minus die Hälfte der Punktzahl die ihr hättet bekommen können.
Ihr dürft den Menschen nicht erzählen dass ihr in einem Spiel seid. 

ERWISCHT!
* Wenn ein Team beim Erledigen einer Aufgabe von einem anderen Team erwischt wird → –50 Punkte Abzug.
* Das andere Team bekommt die 50 Punkte gutgeschrieben.
* Beweis nötig: Foto oder Video, das zeigt, wie die Aufgabe gerade erledigt wird.
* Wenn mehrere Teams gleichzeitig ein anderes Team erwischen → die 50 Punkte werden fair aufgeteilt.
"""

# -----------------------------
# Handler für /regeln
# -----------------------------
async def regeln_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    # Nur in Gruppen erlauben
    if update.effective_chat.type not in ["group", "supergroup"]:
        await update.message.reply_text("Dieser Command funktioniert nur in Gruppen.")
        return

    await update.message.reply_text(regeln_text, parse_mode=ParseMode.MARKDOWN)


# -----------------------------
# Dynamische Handler-Funktion
# -----------------------------
def make_handler(num):
    async def handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
        # Nur in Gruppen erlauben
        if update.effective_chat.type not in ["group", "supergroup"]:
            await update.message.reply_text("Piss dich du Schummler")
            return

        # Aufgabe senden
        await update.message.reply_text(aufgaben[num], parse_mode=ParseMode.MARKDOWN)
    return handler

# -----------------------------
# Bot Setup
# -----------------------------
app = ApplicationBuilder().token("8289253508:AAFHPYHuTMvhg7EubbY74DHJL9mmQz7EEX4").build()

# Erstelle für jede Aufgabe einen eigenen CommandHandler
for i in range(1, 28):
    app.add_handler(CommandHandler(f"aufgabe{i}", make_handler(str(i))))

app.add_handler(CommandHandler("regeln", regeln_handler))

print("Bot läuft...")
app.run_polling()
