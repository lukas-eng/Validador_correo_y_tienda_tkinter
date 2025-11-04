import tkinter as tk
from tkinter import messagebox
from datetime import datetime

class PestañaCarrito:
    def __init__(self, notebook, datos, app_principal):
        self.datos = datos
        self.app_principal = app_principal
        
        # Crear frame principal
        self.frame = tk.Frame(notebook, bg="white")
        notebook.add(self.frame, text="🛒 Carrito")
        
        self.crear_interfaz()
    
    def crear_interfaz(self):
        # Título
        titulo = tk.Label(self.frame, text="Tu Carrito de Compras", 
                         font=("Arial", 20, "bold"), bg="white", fg="#2c3e50")
        titulo.pack(pady=20)
        
        # Frame para lista de productos
        self.frame_lista = tk.Frame(self.frame, bg="white")
        self.frame_lista.pack(fill="both", expand=True, padx=20, pady=10)
        
        # Frame inferior para total y botones
        frame_inferior = tk.Frame(self.frame, bg="white")
        frame_inferior.pack(fill="x", padx=20, pady=20)
        
        # Total
        self.label_total = tk.Label(frame_inferior, text="Total: $0.00", 
                                    font=("Arial", 18, "bold"), 
                                    bg="white", fg="#27ae60")
        self.label_total.pack(pady=10)
        
        # Botones
        frame_botones = tk.Frame(frame_inferior, bg="white")
        frame_botones.pack()
        
        tk.Button(frame_botones, text="🗑️ Vaciar Carrito", 
                 font=("Arial", 12), bg="#e74c3c", fg="white",
                 command=self.vaciar_carrito, cursor="hand2").pack(side="left", padx=5)
        
        tk.Button(frame_botones, text="💳 Confirmar Pago", 
                 font=("Arial", 12, "bold"), bg="#27ae60", fg="white",
                 command=self.confirmar_pago, cursor="hand2").pack(side="left", padx=5)
        
        self.actualizar()
    
    def actualizar(self):
        # Limpiar lista actual
        for widget in self.frame_lista.winfo_children():
            widget.destroy()
        
        if not self.datos.carrito:
            tk.Label(self.frame_lista, 
                    text="Tu carrito está vacío 🛒", 
                    font=("Arial", 14), bg="white", fg="#95a5a6").pack(pady=50)
            self.label_total.config(text="Total: $0.00")
            return
        
        # Mostrar productos en carrito
        total = 0
        for id_prod, item in self.datos.carrito.items():
            prod = item["producto"]
            cant = item["cantidad"]
            subtotal = prod["precio"] * cant
            total += subtotal
            
            # Frame para cada item
            frame_item = tk.Frame(self.frame_lista, bg="#ecf0f1", 
                                 relief="solid", borderwidth=1)
            frame_item.pack(fill="x", pady=5)
            
            # Contenido del item
            tk.Label(frame_item, text=prod["imagen"], 
                    font=("Arial", 30), bg="#ecf0f1").pack(side="left", padx=10)
            
            info_frame = tk.Frame(frame_item, bg="#ecf0f1")
            info_frame.pack(side="left", fill="x", expand=True, pady=10)
            
            tk.Label(info_frame, text=prod["nombre"], 
                    font=("Arial", 12, "bold"), bg="#ecf0f1").pack(anchor="w")
            tk.Label(info_frame, 
                    text=f"Cantidad: {cant} | Precio unitario: ${prod['precio']:.2f}", 
                    font=("Arial", 10), bg="#ecf0f1", fg="#7f8c8d").pack(anchor="w")
            
            tk.Label(frame_item, text=f"${subtotal:.2f}", 
                    font=("Arial", 14, "bold"), 
                    bg="#ecf0f1", fg="#27ae60").pack(side="right", padx=20)
            
            # Botón eliminar
            tk.Button(frame_item, text="❌", bg="#e74c3c", fg="white",
                     command=lambda i=id_prod: self.eliminar_del_carrito(i)).pack(side="right", padx=5)
        
        self.label_total.config(text=f"Total: ${total:.2f}")
    
    def eliminar_del_carrito(self, id_producto):
        if id_producto in self.datos.carrito:
            del self.datos.carrito[id_producto]
            self.actualizar()
    
    def vaciar_carrito(self):
        if self.datos.carrito:
            if messagebox.askyesno("Confirmar", "¿Vaciar todo el carrito?"):
                self.datos.carrito = {}
                self.actualizar()
    
    def confirmar_pago(self):
        if not self.datos.carrito:
            messagebox.showwarning("Carrito vacío", 
                                 "Agrega productos antes de confirmar el pago")
            return
        
        # Calcular total
        total = sum(item["producto"]["precio"] * item["cantidad"] 
                   for item in self.datos.carrito.values())
        
        # Crear pedido
        pedido = {
            "id": len(self.datos.historial_pedidos) + 1,
            "fecha": datetime.now().strftime("%d/%m/%Y %H:%M"),
            "productos": list(self.datos.carrito.values()),
            "total": total,
            "estado": "Procesando"
        }
        
        self.datos.historial_pedidos.append(pedido)
        
        # Limpiar carrito
        self.datos.carrito = {}
        self.actualizar()
        
        # Actualizar historial
        self.app_principal.pestaña_historial.actualizar()
        
        messagebox.showinfo("¡Pago Confirmado!", 
                          f"Pedido #{pedido['id']} realizado con éxito\n"
                          f"Total: ${total:.2f}\n\n"
                          f"Revisa el historial de pedidos")
        
        # Cambiar a pestaña de historial
        self.app_principal.cambiar_a_historial()