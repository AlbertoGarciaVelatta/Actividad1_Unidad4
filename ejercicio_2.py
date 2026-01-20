import tkinter as tk
from tkinter import scrolledtext
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart

def enviar_correo():
    # Desactivar botón durante el envío
    btn_enviar.config(state=tk.DISABLED)
    log_area.insert(tk.END, "[INFO] Preparando envío...\n")
    
    try:
        # 1. Obtener datos de la interfaz
        host = entry_host.get()
        port = int(entry_port.get())
        user = entry_user.get()
        password = entry_password.get()
        remitente = entry_from.get()
        destinatario = entry_to.get()
        asunto = entry_subject.get()
        cuerpo_html = html_area.get("1.0", tk.END)

        # 2. Configurar el mensaje
        mensaje = MIMEMultipart()
        mensaje["From"] = remitente
        mensaje["To"] = destinatario
        mensaje["Subject"] = asunto
        mensaje.attach(MIMEText(cuerpo_html, "html"))

        # 3. Conexión SMTP
        log_area.insert(tk.END, f"[INFO] Conectando a {host}:{port}...\n")
        server = smtplib.SMTP(host, port)
        
        log_area.insert(tk.END, "[INFO] EHLO...\n")
        log_area.insert(tk.END, "[INFO] LOGIN...\n")
        server.login(user, password)
        
        log_area.insert(tk.END, "[INFO] SEND...\n")
        server.sendmail(remitente, destinatario, mensaje.as_string())
        server.quit()

        log_area.insert(tk.END, "[OK] Mensaje enviado. Revisa el Inbox de Mailtrap.\n")
    
    except Exception as e:
        log_area.insert(tk.END, f"[ERROR] {str(e)}\n")
    
    finally:
        btn_enviar.config(state=tk.NORMAL)

# --- Configuración de la Ventana Principal ---
root = tk.Tk()
root.title("Envío SMTP (Mailtrap/Sandbox)")

# Sección de Configuración
frame_config = tk.LabelFrame(root, text="Configuración SMTP")
frame_config.pack(padx=10, pady=5, fill="x")

# (Aquí deberás crear los Labels y Entrys para Host, Port, User, Pass, etc.)
# Ejemplo rápido para el Host:
tk.Label(frame_config, text="HOST").grid(row=0, column=0)
entry_host = tk.Entry(frame_config)
entry_host.insert(0, "sandbox.smtp.mailtrap.io")
entry_host.grid(row=0, column=1)

tk.Label(frame_config, text="PORT").grid(row=0, column=2)
entry_port = tk.Entry(frame_config) # <-- Esto es lo que te faltaba
entry_port.insert(0, "2525")
entry_port.grid(row=0, column=3)

tk.Label(frame_config, text="USERNAME").grid(row=1, column=0)
entry_user = tk.Entry(frame_config)
entry_user.insert(0, "d2ce4569d75c2d") # Tu usuario de Mailtrap
entry_user.grid(row=1, column=1)

tk.Label(frame_config, text="PASSWORD").grid(row=1, column=2)
entry_password = tk.Entry(frame_config, show="*")
entry_password.grid(row=1, column=3)

tk.Label(frame_config, text="FROM").grid(row=2, column=0)
entry_from = tk.Entry(frame_config)
entry_from.grid(row=2, column=1)

tk.Label(frame_config, text="TO").grid(row=2, column=2)
entry_to = tk.Entry(frame_config)
entry_to.grid(row=2, column=3)

tk.Label(frame_config, text="SUBJECT").grid(row=3, column=0)
entry_subject = tk.Entry(frame_config)
entry_subject.grid(row=3, column=1)

# ... (Repetir para PORT, USERNAME, PASSWORD, FROM, TO, SUBJECT) ...

# Sección de Mensaje y Log
frame_cuerpo = tk.Frame(root)
frame_cuerpo.pack(padx=10, pady=5, fill="both", expand=True)

# Ventana Izquierda: HTML
tk.Label(frame_cuerpo, text="Cuerpo del correo (HTML)").grid(row=0, column=0)
html_area = scrolledtext.ScrolledText(frame_cuerpo, width=40, height=15)
html_area.grid(row=1, column=0, padx=5)

# Ventana Derecha: Log/Salida
tk.Label(frame_cuerpo, text="Salida / Log").grid(row=0, column=1)
log_area = scrolledtext.ScrolledText(frame_cuerpo, width=40, height=15)
log_area.grid(row=1, column=1, padx=5)

btn_enviar = tk.Button(root, text="ENVIAR", bg="red", fg="white", command=enviar_correo)
btn_enviar.pack(pady=10)

root.mainloop()