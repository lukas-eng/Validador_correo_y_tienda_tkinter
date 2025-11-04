import tkinter as tk
from tkinter import ttk, messagebox

class PestañaHistorial:
    def __init__(self, notebook, datos, app_principal):
        self.datos = datos
        self.app_principal = app_principal
        
        # Crear frame principal
        self.frame = tk.Frame(notebook, bg="white")
        notebook.add(self.frame, text="📋 Historial")
        
        self.crear_interfaz()
    
    def crear_interfaz(self):
        # Título
        titulo = tk.Label(self.frame, text="Historial de Pedidos", 
                         font=("Arial", 20, "bold"), bg="white", fg="#2c3e50")
        titulo.pack(pady=20)
        
        # Frame con scroll
        canvas = tk.Canvas(self.frame, bg="white")
        scrollbar = ttk.Scrollbar(self.frame, orient="vertical", 
                                 command=canvas.yview)
        self.frame_lista_pedidos = tk.Frame(canvas, bg="white")
        
        self.frame_lista_pedidos.bind(
            "<Configure>",
            lambda e: canvas.configure(scrollregion=canvas.bbox("all"))
        )
        
        canvas.create_window((0, 0), window=self.frame_lista_pedidos, anchor="nw")
        canvas.configure(yscrollcommand=scrollbar.set)
        
        canvas.pack(side="left", fill="both", expand=True, padx=20)
        scrollbar.pack(side="right", fill="y")
        
        self.actualizar()
    
    def actualizar(self):
        # Limpiar lista
        for widget in self.frame_lista_pedidos.winfo_children():
            widget.destroy()
        
        if not self.datos.historial_pedidos:
            tk.Label(self.frame_lista_pedidos, 
                    text="No hay pedidos aún 📦", 
                    font=("Arial", 14), bg="white", fg="#95a5a6").pack(pady=50)
            return
        
        # Mostrar pedidos (más recientes primero)
        for pedido in reversed(self.datos.historial_pedidos):
            self.crear_tarjeta_pedido(pedido)
    
    def crear_tarjeta_pedido(self, pedido):
        # Frame principal del pedido
        card = tk.Frame(self.frame_lista_pedidos, bg="#ecf0f1", 
                       relief="raised", borderwidth=2)
        card.pack(fill="x", pady=10, padx=10)
        
        # Header del pedido
        header = tk.Frame(card, bg="#34495e")
        header.pack(fill="x")
        
        tk.Label(header, text=f"Pedido #{pedido['id']}", 
                font=("Arial", 14, "bold"), bg="#34495e", fg="white").pack(side="left", padx=15, pady=10)
        
        tk.Label(header, text=pedido["fecha"], 
                font=("Arial", 10), bg="#34495e", fg="white").pack(side="left")
        
        # Estado con color
        color_estado = {"Procesando": "#f39c12", "En camino": "#3498db", 
                       "Entregado": "#27ae60"}
        estado_color = color_estado.get(pedido["estado"], "#95a5a6")
        
        tk.Label(header, text=pedido["estado"], 
                font=("Arial", 10, "bold"), bg=estado_color, 
                fg="white").pack(side="right", padx=15)
        
        # Contenido del pedido
        contenido = tk.Frame(card, bg="#ecf0f1")
        contenido.pack(fill="both", padx=15, pady=10)
        
        tk.Label(contenido, text="Productos:", 
                font=("Arial", 11, "bold"), bg="#ecf0f1").pack(anchor="w")
        
        for item in pedido["productos"]:
            prod = item["producto"]
            cant = item["cantidad"]
            tk.Label(contenido, 
                    text=f"  • {prod['imagen']} {cant}x {prod['nombre']} - ${prod['precio']*cant:.2f}", 
                    font=("Arial", 10), bg="#ecf0f1").pack(anchor="w", pady=2)
        
        # Total
        tk.Label(contenido, text=f"Total: ${pedido['total']:.2f}", 
                font=("Arial", 13, "bold"), bg="#ecf0f1", 
                fg="#27ae60").pack(anchor="e", pady=5)
        
        # Botón cambiar estado
        btn_frame = tk.Frame(card, bg="#ecf0f1")
        btn_frame.pack(pady=5)
        
        if pedido["estado"] != "Entregado":
            tk.Button(btn_frame, text="Actualizar Estado →", 
                     bg="#3498db", fg="white",
                     command=lambda p=pedido: self.actualizar_estado_pedido(p)).pack()
    
    def actualizar_estado_pedido(self, pedido):
        estados = ["Procesando", "En camino", "Entregado"]
        idx_actual = estados.index(pedido["estado"])
        
        if idx_actual < len(estados) - 1:
            pedido["estado"] = estados[idx_actual + 1]
            self.actualizar()
            messagebox.showinfo("Estado actualizado", 
                              f"Pedido #{pedido['id']} ahora está: {pedido['estado']}") 