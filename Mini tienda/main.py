import tkinter as tk
from tkinter import ttk

# Datos compartidos entre todas las pestañas
class DatosTienda:
    def __init__(self):
        self.productos = [
            {"id": 1, "nombre": "Laptop Gaming", "precio": 1200.009, "imagen": "💻"},
            {"id": 2, "nombre": "Mouse Inalámbrico", "precio": 25.500, "imagen": "🖱️"},
            {"id": 3, "nombre": "Teclado Mecánico", "precio": 85.000, "imagen": "⌨️"},
            {"id": 4, "nombre": "Monitor 27\"", "precio": 350.000, "imagen": "🖥️"},
            {"id": 5, "nombre": "Auriculares RGB", "precio": 75.000, "imagen": "🎧"},
        ]
        self.carrito = {}  # {id_producto: {"producto": {...}, "cantidad": int}}
        self.historial_pedidos = []

# Clase principal
class MiniTienda:
    def __init__(self, root):
        self.root = root
        self.root.title("Mini Tienda")
        self.root.geometry("900x600")
        self.root.configure(bg="#f0f0f0")
        
        # Datos compartidos
        self.datos = DatosTienda()
        
        # Notebook de pestañas
        self.notebook = ttk.Notebook(root)
        self.notebook.pack(fill="both", expand=True, padx=10, pady=10)
        
        # Importar y crear pestañas
        from productos_tab import PestañaProductos
        from carrito_tab import PestañaCarrito
        from historial_tab import PestañaHistorial
        
        self.pestaña_productos = PestañaProductos(self.notebook, self.datos, self)
        self.pestaña_carrito = PestañaCarrito(self.notebook, self.datos, self)
        self.pestaña_historial = PestañaHistorial(self.notebook, self.datos, self)
        
    def cambiar_a_historial(self):
        """Cambia a la pestaña de historial"""
        self.notebook.select(2)

if __name__ == "__main__":
    root = tk.Tk()
    app = MiniTienda(root)
    root.mainloop()
