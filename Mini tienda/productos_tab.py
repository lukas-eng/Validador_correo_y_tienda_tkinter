import tkinter as tk
from tkinter import messagebox

class PestañaProductos:
    def __init__(self, notebook, datos, app_principal):
        self.datos = datos
        self.app_principal = app_principal
        
        # Crear frame principal
        self.frame = tk.Frame(notebook, bg="white")
        notebook.add(self.frame, text="🛍️ Productos")
        
        self.crear_interfaz()
    
    def crear_interfaz(self):
        # Título
        titulo = tk.Label(self.frame, text="Catálogo de Productos", 
                         font=("Arial", 20, "bold"), bg="white", fg="#2c3e50")
        titulo.pack(pady=20)
        
        # Frame con scroll para productos
        canvas = tk.Canvas(self.frame, bg="white")
        scrollbar = tk.Scrollbar(self.frame, orient="vertical", command=canvas.yview)
        scrollable_frame = tk.Frame(canvas, bg="white")
        
        scrollable_frame.bind(
            "<Configure>",
            lambda e: canvas.configure(scrollregion=canvas.bbox("all"))
        )
        
        canvas.create_window((0, 0), window=scrollable_frame, anchor="nw")
        canvas.configure(yscrollcommand=scrollbar.set)
        
        # Mostrar productos en grid
        for i, prod in enumerate(self.datos.productos):
            self.crear_tarjeta_producto(scrollable_frame, prod, i)
        
        canvas.pack(side="left", fill="both", expand=True, padx=20)
        scrollbar.pack(side="right", fill="y")
    
    def crear_tarjeta_producto(self, parent, producto, index):
        # Frame para cada producto
        card = tk.Frame(parent, bg="#ecf0f1", relief="raised", borderwidth=2)
        card.grid(row=index//2, column=index%2, padx=15, pady=15, sticky="nsew")
        
        # Configurar pesos de columnas
        parent.grid_columnconfigure(0, weight=1)
        parent.grid_columnconfigure(1, weight=1)
        
        # Emoji como imagen
        emoji = tk.Label(card, text=producto["imagen"], font=("Arial", 60), bg="#ecf0f1")
        emoji.pack(pady=10)
        
        # Nombre
        nombre = tk.Label(card, text=producto["nombre"], 
                         font=("Arial", 14, "bold"), bg="#ecf0f1")
        nombre.pack()
        
        # Precio
        precio = tk.Label(card, text=f"${producto['precio']:.2f}", 
                         font=("Arial", 12), bg="#ecf0f1", fg="#27ae60")
        precio.pack(pady=5)
        
        # Frame para cantidad
        frame_cant = tk.Frame(card, bg="#ecf0f1")
        frame_cant.pack(pady=10)
        
        tk.Label(frame_cant, text="Cantidad:", bg="#ecf0f1").pack(side="left", padx=5)
        
        cantidad_var = tk.IntVar(value=1)
        spinbox = tk.Spinbox(frame_cant, from_=1, to=99, width=5, 
                            textvariable=cantidad_var)
        spinbox.pack(side="left")
        
        # Botón agregar
        btn = tk.Button(card, text="🛒 Agregar al Carrito", 
                       font=("Arial", 10, "bold"),
                       bg="#3498db", fg="white", 
                       cursor="hand2",
                       command=lambda p=producto, c=cantidad_var: self.agregar_al_carrito(p, c.get()))
        btn.pack(pady=10, padx=20, fill="x")
    
    def agregar_al_carrito(self, producto, cantidad):
        id_prod = producto["id"]
        if id_prod in self.datos.carrito:
            self.datos.carrito[id_prod]["cantidad"] += cantidad
        else:
            self.datos.carrito[id_prod] = {
                "producto": producto,
                "cantidad": cantidad
            }
        
        messagebox.showinfo("Éxito", 
                          f"✓ {cantidad}x {producto['nombre']} agregado al carrito")
        
        # Actualizar la pestaña de carrito
        self.app_principal.pestaña_carrito.actualizar()
