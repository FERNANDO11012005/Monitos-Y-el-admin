from tkinter import *
import pyttsx3
import speech_recognition as sr
import datetime
import wikipedia
import webbrowser
import os
import random
from tkinter import messagebox
from textblob import TextBlob
import pywhatkit
import psycopg2

fe = datetime.datetime.now().strftime('%d-%m-%Y')

def Detener():
    messagebox.showinfo(message="Saliendo del asistente / Proyecto de Innovación", title="Asistente STICH22")
    ventana.destroy()

def Decir(audio):
    engine.say(audio)
    engine.runAndWait()

def Saludar():
    hour = int(datetime.datetime.now().hour)
    if(hour>=0 and hour<12):
        Decir("Buenos dias!")
    elif(hour>=12 and hour<18):
        Decir("Buenas tardes!")
    else:
        Decir("Buenas noches!")
    Decir("Mi nombre es STICH22, soy el asistente del profesor Wilbert, en que le puedo ayudar")

# --- CONFIGURACIÓN DE VOZ ---
wikipedia.set_lang("es")
engine = pyttsx3.init("sapi5")
voices = engine.getProperty("voices")
engine.setProperty("voice", voices[0].id)

# --- CONEXIÓN A POSTGRESQL EN AZURE ---
try:
    conexion = psycopg2.connect(
        host="senati.postgres.database.azure.com",
        dbname="dbsenati",                 
        user="rodrigo",             
        password="!Plazaveaxd147",       
        port=5432,
        sslmode="require"
    )
    cursor = conexion.cursor()
    print("✅ Conexión exitosa a PostgreSQL en Azure.")

    # Crear tablas si no existen
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS tasistencia (
        codalumno VARCHAR(20) PRIMARY KEY,
        nombres VARCHAR(100),
        situacion VARCHAR(20)
    );
    """)

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS tchistes (
        id SERIAL PRIMARY KEY,
        texto TEXT
    );
    """)

    conexion.commit()

except Exception as e:
    print("❌ Error al conectar a PostgreSQL:", e)

def Consulta():
    r = sr.Recognizer()
    with sr.Microphone() as source:
        print("Escuchando...")
        r.pause_threshold = 1
        audio = r.listen(source)

    try:
        print("Analizando...")
        query = r.recognize_google(audio, language="es-ES")
        print(f"El usuario dijo: {query}\n")
    except Exception:
        print("Repita por favor...")
        return "None"

    return query.lower()

def main(res, sal):
    if(res == "SI"):
        if(sal == "CONSALUDO"):
            Saludar()
        bucle = True
        while bucle:
            query = Consulta()

            if("wikipedia" in query):
                Decir("Buscando en Wikipedia...")
                query = query.replace("buscar en wikipedia", "")
                results = wikipedia.summary(query, sentences=1)
                Decir("De acuerdo a Wikipedia")
                print(results)
                Decir(results)

            elif("google" in query):
                query = query.replace("buscar en google", "")
                webbrowser.open("https://www.google.com/search?q=" + query)

            elif("pausa" in query):
                Decir("De acuerdo, entramos en pausa")
                print("Estamos en pausa")
                bucle = False

            elif("reiniciamos" in query):
                Decir("Ok, empecemos nuevamente")
                print("Estamos reiniciando el asistente")
                bucle = True

            elif("escuchar música" in query):
                song = query.replace("reproduce musica", "")
                Decir("Reproduciendo música")
                music_dir = "d:\\python\\Music"
                songs = os.listdir(music_dir)
                os.startfile(os.path.join(music_dir, songs[random.randint(0, 2)]))

            elif("dame el tiempo" in query):
                strTime = datetime.datetime.now().strftime("%H:%M:%S")
                strFecha = datetime.datetime.now().strftime('%d-%m-%Y')
                print(strFecha)
                print(strTime)
                Decir(f"La fecha actual es {strFecha}")
                Decir(f"Y la hora es {strTime}")

            elif("reproduce" in query):
                song = query.replace("reproduce en youtube", "")
                Decir("Reproduciendo en YouTube: " + song)
                pywhatkit.playonyt(song)

            elif("los objetivos" in query):
                with open("d:/python/objetivos.txt", "r", encoding="utf-8") as archivo:
                    for linea in archivo:
                        print(linea)
                        Decir(linea)

            elif("charla" in query):
                with open("d:/python/charla.txt", "r", encoding="utf-8") as archivo:
                    for linea in archivo:
                        print(linea)
                        Decir(linea)

            elif("bienvenido" in query):
                Decir("Bien, gracias profesor. Estoy listo para empezar")

            elif("gracias" in query):
                Decir("Ok profesor, sigamos")

            elif("chiste" in query):
                print("===================================")
                print("Un chiste")
                print("===================================")
                cursor.execute("SELECT texto FROM tchistes ORDER BY RANDOM() LIMIT 1;")
                chistes = cursor.fetchall()
                for chiste in chistes:
                    print(chiste[0])
                    Decir(chiste[0])

            elif("lista de alumnos" in query):
                print("===================================")
                print("Lista de alumnos")
                print("===================================")
                Decir("Ok, esta es la lista de alumnos")
                cursor.execute("SELECT codalumno, nombres FROM tasistencia;")
                alumnos = cursor.fetchall()
                for alumno in alumnos:
                    print(alumno[0] + " " + alumno[1])

            elif("llamar asistencia" in query):
                print("===================================")
                print("LLAMANDO ASISTENCIA DEL " + str(fe))
                print("===================================")
                Decir("Llamando asistencia del " + str(fe))
                Decir("Presten atención")

                try:
                    cursor.execute("SELECT codalumno, nombres FROM tasistencia;")
                    alumnos = cursor.fetchall()
                    for alumno in alumnos:
                        print(alumno[0] + " " + alumno[1])
                        Decir(alumno[1])

                        r = sr.Recognizer()
                        with sr.Microphone() as source:
                            print("Responda...")
                            audio = r.listen(source)

                        try:
                            print("Verificando respuesta...")
                            query = r.recognize_google(audio, language="es-ES")
                            query = query.replace("senté", "presente").replace("presidente", "presente")
                            query = query.replace("alto", "faltó")
                            print(f"El alumno respondió: {query}\n")

                            cursor.execute("UPDATE tasistencia SET situacion = %s WHERE codalumno = %s;", (query, alumno[0]))
                            conexion.commit()

                        except Exception:
                            print("Ocurrió un error con el asistente...")
                            cursor.execute("UPDATE tasistencia SET situacion = 'NO RESPONDIO' WHERE codalumno = %s;", (alumno[0],))
                            conexion.commit()

                    Decir("Estos son los resultados de la asistencia del día " + str(fe))
                    print("RESULTADOS DE LA ASISTENCIA")
                    print("============================")
                    cursor.execute("SELECT situacion, COUNT(*) FROM tasistencia GROUP BY situacion;")
                    rs = cursor.fetchall()
                    for resultado in rs:
                        print(resultado[0].upper() + " " + str(resultado[1]))

                except Exception as e:
                    print("Ocurrió un error al consultar: ", e)
                finally:
                    print("Final asistencia")

            elif("datos del curso" in query):
                with open("d:/python/datoscurso.txt", "r", encoding="utf-8") as archivo:
                    for linea in archivo:
                        print(linea)
                        Decir(linea)

            elif("traduce el texto" in query):
                with open("d:/python/textoeningles.txt", "r") as archivo:
                    for linea in archivo:
                        print(linea)
                        Decir(linea)

                eb = TextBlob(linea)
                te = eb.translate(from_lang='en', to='es')
                print("TEXTO TRADUCIDO")
                print("===============")
                print(te)
                with open("d:/python/textotraducido.txt", "w", encoding="utf-8") as f:
                    f.write(str(te))
                Decir(str(te))

# --- INTERFAZ GRÁFICA ---
ventana = Tk()
ventana.geometry("600x270")
ventana.title("Asistente virtual del Senati / Proyecto de Innovación 2022")
ventana['bg'] = '#0059b3'

lbl = Label(ventana, fg="#ffffff", bg="#0059b3", text="Soy Stich22", font=("Arial Bold", 30))
lbl.place(x=10, y=10)

logo = PhotoImage(file='logo1.png')

tit = Label(ventana, fg="#ffffff", bg="#0059b3", text="Asistente virtual", font=("Arial Bold", 22))
tit.place(x=300, y=70)

tit1 = Label(ventana, fg="#ffffff", bg="#0059b3", text="del SENATI", font=("Arial Bold", 22))
tit1.place(x=325, y=120)

butini = Button(ventana, fg="#ffffff", bg="#0059b3", text="  Iniciar ", font=("Arial Bold", 16), command=lambda: main("SI", "CONSALUDO"))
butini.place(x=250, y=210)

butre = Button(ventana, fg="#ffffff", bg="#0059b3", text=" Reiniciar ", font=("Arial Bold", 16), command=lambda: main("SI", "SINSALUDO"))
butre.place(x=350, y=210)

butdet = Button(ventana, fg="#ffffff", bg="#0059b3", text="   Salir    ", font=("Arial Bold", 16), command=Detener)
butdet.place(x=480, y=210)

asis = Label(ventana, image=logo, borderwidth=0).place(x=40, y=60)

ventana.mainloop()
