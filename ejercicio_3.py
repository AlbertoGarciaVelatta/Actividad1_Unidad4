import tkinter as tk
from tkinter import ttk, scrolledtext
import socket
import ntplib
from datetime import datetime

class NetworkLab:
    def __init__(self, root):
        self.root = root
        self.root.title("NetworkLab - DNS & NTP")
        
        # Crear pestañas (Tabs) para organizar los protocolos
        self.tab_control = ttk.Notebook(root)
        self.tab_dns = ttk.Frame(self.tab_control)
        self.tab_ntp = ttk.Frame(self.tab_control)
        
        self.tab_control.add(self.tab_dns, text='DNS')
        self.tab_control.add(self.tab_ntp, text='NTP')
        self.tab_control.pack(expand=1, fill="both")
        
        self.setup_dns_ui()
        self.setup_ntp_ui()

    # --- Lógica y UI de DNS ---
    def setup_dns_ui(self):
        tk.Label(self.tab_dns, text="Host o IP:").pack(pady=5)
        self.dns_input = tk.Entry(self.tab_dns, width=50)
        self.dns_input.pack(pady=5)
        
        btn_dns = tk.Button(self.tab_dns, text="RESOLVER", command=self.resolver_dns)
        btn_dns.pack(pady=5)
        
        self.dns_log = scrolledtext.ScrolledText(self.tab_dns, width=60, height=10)
        self.dns_log.pack(pady=10)

    def resolver_dns(self):
        query = self.dns_input.get()
        self.dns_log.insert(tk.END, f"[INFO] Resolviendo: {query}\n")
        try:
            # Intenta resolución directa (Nombre -> IP)
            ip = socket.gethostbyname(query)
            self.dns_log.insert(tk.END, f"[OK] IP encontrada: {ip}\n")
        except:
            try:
                # Intenta resolución inversa (IP -> Nombre)
                nombre = socket.gethostbyaddr(query)
                self.dns_log.insert(tk.END, f"[OK] Host: {nombre[0]}\n")
            except Exception as e:
                self.dns_log.insert(tk.END, f"[ERROR] No se pudo resolver: {e}\n")

    # --- Lógica y UI de NTP ---
    def setup_ntp_ui(self):
        tk.Label(self.tab_ntp, text="Servidor NTP:").pack(pady=5)
        self.ntp_server = tk.Entry(self.tab_ntp, width=50)
        self.ntp_server.insert(0, "pool.ntp.org")
        self.ntp_server.pack(pady=5)
        
        btn_ntp = tk.Button(self.tab_ntp, text="CONSULTAR NTP", bg="red", fg="white", command=self.consultar_ntp)
        btn_ntp.pack(pady=5)
        
        self.ntp_log = scrolledtext.ScrolledText(self.tab_ntp, width=60, height=10)
        self.ntp_log.pack(pady=10)

    def consultar_ntp(self):
        server = self.ntp_server.get()
        self.ntp_log.insert(tk.END, f"[INFO] Conectando a {server}...\n")
        try:
            cliente_ntp = ntplib.NTPClient()
            respuesta = cliente_ntp.request(server, version=3)
            hora = datetime.fromtimestamp(respuesta.tx_time)
            self.ntp_log.insert(tk.END, f"[OK] Hora oficial: {hora}\n")
            self.ntp_log.insert(tk.END, f"[INFO] Diferencia: {respuesta.offset} s\n")
        except Exception as e:
            self.ntp_log.insert(tk.END, f"[ERROR] {e}\n")

if __name__ == "__main__":
    root = tk.Tk()
    app = NetworkLab(root)
    root.mainloop()