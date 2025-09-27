from tkinter import *
from tkinter import messagebox
import random

# Constantes
SIMBOLO_MINA = "x"
SIMBOLO_CELDAS_VACIAS = "#"
LARGO_POR_DEFECTO = 10
CANTIDAD_DE_MINAS_POR_DEFECTO = 15
POSICION_Y_WP = 15
BORDE_PANEL = 15

class Buscaminas:
    def __init__(self):
        # Caja de minas
        self.largo_eje_y = LARGO_POR_DEFECTO
        self.largo_eje_x = LARGO_POR_DEFECTO
        self.cantidad_minas = CANTIDAD_DE_MINAS_POR_DEFECTO
        self.almacen_minas = []
        self.almacen_celdas_sin_minas = []
        self.caja = [[{'valor': SIMBOLO_CELDAS_VACIAS, "boton": None, "estado": 1, "bandera": 0} 
                      for _ in range(self.largo_eje_x)] for _ in range(self.largo_eje_y)]

        # Valores del estado del Juego
        self.n_en_cronometro = 0
        self.terminar = 0
        self.primer_click = 1
        self.dificultad_actual = 1

    def crear_ventana(self):
        # Ventana
        self.ventana = Tk()
        self.ventana.title("Buscaminas")
        self.ventana.resizable(False, False)

        # Menú
        barra_menu = Menu(self.ventana)
        self.ventana.configure(menu=barra_menu)
        dificultades = Menu(barra_menu, tearoff=0)
        dificultades.add_command(label="Baja", command=lambda: self.reiniciar_juego(1))
        dificultades.add_command(label="Media", command=lambda: self.reiniciar_juego(2))
        dificultades.add_command(label="Alta", command=lambda: self.reiniciar_juego(3))
        barra_menu.add_cascade(label="Dificultad", menu=dificultades)

        # Panel
        self.frame_panel = Frame(self.ventana, height=80, relief="sunken", bd=BORDE_PANEL)
        self.frame_panel.pack_propagate(False)
        self.frame_panel.pack(side="top", fill="both")
        
        self.indicador_de_minas = StringVar()
        self.indicador_de_minas.set(self.cantidad_minas)
        self.label_indicador_de_minas = Label(self.frame_panel, textvariable=self.indicador_de_minas)             

        self.boton_reiniciar = Button(self.frame_panel, text="Reiniciar")
        self.boton_reiniciar.configure(command=lambda: self.reiniciar_juego(self.dificultad_actual))

        self.valor_cronometro = StringVar()
        self.valor_cronometro.set(self.n_en_cronometro)
        self.cronometro = Label(self.frame_panel, textvariable=self.valor_cronometro)

        # Caja de minas
        self.frame_caja = Frame(self.ventana, bd=10, relief="ridge")
        self.frame_caja.pack(side="bottom")

    def actualizar_ventana(self):
        self.ventana.update()
        self.frame_panel.configure(width=0)
        self.ventana.update()
        ancho_ventana = self.ventana.winfo_width()

        self.frame_panel.configure(width=ancho_ventana)
        
        self.label_indicador_de_minas.place_forget()
        self.label_indicador_de_minas.place(y=POSICION_Y_WP, x=10)              

        self.boton_reiniciar.place_forget()
        self.boton_reiniciar.place(y=POSICION_Y_WP-2, x=((ancho_ventana/2)-BORDE_PANEL)-29)

        self.cronometro.place_forget()
        self.cronometro.place(y=POSICION_Y_WP, x=ancho_ventana-60)

    def crear_botones(self):
        for fila in range(0, self.largo_eje_y):
            for columna in range(0, self.largo_eje_x):
                boton = Button(self.frame_caja, width=2)
                boton.bind('<Button-1>', self.quitar_boton)
                boton.bind('<Button-2>', self.marcar_celdas_colindantes)
                boton.bind('<ButtonRelease-2>', self.desmarcar_celdas_colindantes)
                boton.bind('<Button-3>', self.bandera)
                boton.grid(row=fila, column=columna)
                self.caja[fila][columna]['boton'] = boton

    def insertar_minas(self):
        for _ in range(self.cantidad_minas):
            while True:
                fila = random.randint(0, self.largo_eje_y-1)
                columna = random.randint(0, self.largo_eje_x-1)
                if self.caja[fila][columna]['valor'] != SIMBOLO_MINA:
                    self.almacen_minas.append((fila, columna))
                    self.caja[fila][columna]['valor'] = SIMBOLO_MINA
                    break

    def insertar_numeros(self):
        cantidad_de_minas = 0
        for fila, _ in enumerate(self.caja):
            for columna, _ in enumerate(self.caja[fila]):
                if self.caja[fila][columna]['valor'] != SIMBOLO_MINA:
                    for celda in self.celdas_colindantes(fila, columna):
                        if celda[0] < 0 or celda[1] < 0 or celda[0] > self.largo_eje_y-1 or celda[1] > self.largo_eje_x-1:
                            continue
                        if self.caja[celda[0]][celda[1]]['valor'] == SIMBOLO_MINA:
                            cantidad_de_minas += 1
                    if cantidad_de_minas:
                        self.caja[fila][columna]['valor'] = cantidad_de_minas

                    self.almacen_celdas_sin_minas.append((fila, columna))
                    cantidad_de_minas = 0

    def celdas_colindantes(self, y, x):
        return ((y-1, x-1), (y-1, x), (y-1, x+1), (y, x-1), (y, x+1), (y+1, x-1), (y+1, x), (y+1, x+1))

    def mostrar_minas(self):
        for mina in self.almacen_minas:
            self.mostrar_valor(mina[0], mina[1])

    def mostrar_valor(self, fila, columna):
        self.caja[fila][columna]['boton'].destroy()
        self.caja[fila][columna]['boton'] = Label(self.frame_caja, text=self.caja[fila][columna]['valor'], width=2, anchor="center")
        self.caja[fila][columna]['boton'].bind('<Button-2>', self.marcar_celdas_colindantes)
        self.caja[fila][columna]['boton'].bind('<ButtonRelease-2>', self.desmarcar_celdas_colindantes)
        self.caja[fila][columna]['boton'].grid(row=fila, column=columna)
        self.caja[fila][columna]['estado'] = 0

    def celdas_vacias(self, fila, columna):
        for celda in self.celdas_colindantes(fila, columna):
            if celda[0] < 0 or celda[1] < 0 or celda[0] > self.largo_eje_y-1 or celda[1] > self.largo_eje_x-1:
                continue
            if self.caja[celda[0]][celda[1]]['estado'] == 1:
                self.mostrar_valor(celda[0], celda[1])
                if self.caja[celda[0]][celda[1]]['valor'] == SIMBOLO_CELDAS_VACIAS:
                    self.celdas_vacias(celda[0], celda[1])
                else:
                    continue
            else:
                continue

    def coordenadas_boton(self, boton):
        return (boton['row'], boton['column'])

    def pulsacion(self, click=None):
        if self.primer_click:
            self.terminar = 0
            if click == 1:
                self.primer_click = 0
                self.contador_segundos()

        if self.terminar:
            return False
        
        return True

    def quitar_boton(self, event):
        if not self.pulsacion(1):
            return

        coord = self.coordenadas_boton(event.widget.grid_info())
        self.mostrar_valor(coord[0], coord[1])

        if self.caja[coord[0]][coord[1]]['valor'] == SIMBOLO_MINA:
            self.mostrar_minas()
            self.terminar = 1
            return

        elif self.caja[coord[0]][coord[1]]['valor'] == SIMBOLO_CELDAS_VACIAS:
            self.celdas_vacias(coord[0], coord[1])

        celdas_ocultas_sin_minas = 0
        for celda in self.almacen_celdas_sin_minas:
            if self.caja[celda[0]][celda[1]]['estado'] == 1:
                celdas_ocultas_sin_minas += 1

        if celdas_ocultas_sin_minas == 0:
            self.partida_ganada()

    def bandera(self, event):
        if not self.pulsacion():
            return
        
        coord = self.coordenadas_boton(event.widget.grid_info())
        if self.caja[coord[0]][coord[1]]['bandera']:
            self.caja[coord[0]][coord[1]]['bandera'] = 0
            self.caja[coord[0]][coord[1]]['boton'].configure(text="")
        
        else:
            self.caja[coord[0]][coord[1]]['bandera'] = 1
            self.caja[coord[0]][coord[1]]['boton'].config(text="+")

    def marcar_celdas_colindantes(self, event):
        if not self.pulsacion():
            return
        
        coord = self.coordenadas_boton(event.widget.grid_info())
        for celda in self.celdas_colindantes(coord[0], coord[1]):
            if celda[0] < 0 or celda[1] < 0 or celda[0] > self.largo_eje_y-1 or celda[1] > self.largo_eje_x-1:
                continue
            if self.caja[coord[0]][coord[1]]['estado']:
                self.caja[coord[0]][coord[1]]['boton'].configure(relief="sunken")
            if self.caja[celda[0]][celda[1]]['estado']:
                self.caja[celda[0]][celda[1]]['boton'].configure(relief="sunken")

    def desmarcar_celdas_colindantes(self, event):
        if not self.pulsacion():
            return

        coord = self.coordenadas_boton(event.widget.grid_info())
        for celda in self.celdas_colindantes(coord[0], coord[1]):
            if celda[0] < 0 or celda[1] < 0 or celda[0] > self.largo_eje_y-1 or celda[1] > self.largo_eje_x-1:
                continue
            if self.caja[coord[0]][coord[1]]['estado']:
                self.caja[coord[0]][coord[1]]['boton'].configure(relief="raised")
            if self.caja[celda[0]][celda[1]]['estado']:
                self.caja[celda[0]][celda[1]]['boton'].configure(relief="raised")

    def contador_segundos(self):
        if self.terminar:
            return

        self.n_en_cronometro += 1
        self.valor_cronometro.set(str(self.n_en_cronometro))
        self.ventana.after(1000, self.contador_segundos)

    def partida_ganada(self):
        self.terminar = 1
        messagebox.showinfo("¡GANASTE!", "Felicidades, esquivaste todas las minas, eres un crack")
        self.reiniciar_juego(self.dificultad_actual)

    def iniciar_juego(self):
        self.crear_ventana()
        self.crear_botones()
        self.actualizar_ventana()
        self.insertar_minas()
        self.insertar_numeros()
        self.ventana.mainloop()

    def reiniciar_juego(self, diff=None):
        # Cambiar dificultad
        if diff == 1:
            self.largo_eje_y = 10
            self.largo_eje_x = 10
            self.cantidad_minas = 15
        elif diff == 2:
            self.largo_eje_y = 15
            self.largo_eje_x = 15
            self.cantidad_minas = 50
        elif diff == 3:
            self.largo_eje_y = 20
            self.largo_eje_x = 20
            self.cantidad_minas = 150
        if diff:
            self.dificultad_actual = diff

        # Destruir widgets hijos dentro de la caja para evitar fantasmas
        for fila in self.caja:
            for columna in fila:
                columna['boton'].destroy()
        # Destruir contenedor de la caja de minas
        self.frame_caja.destroy()
        self.frame_caja = Frame(self.ventana, bd=10, relief="ridge")
        self.frame_caja.pack(side="bottom")
                
        # Restablecer valores
        self.terminar = 1
        self.n_en_cronometro = 0
        self.primer_click = 1
        self.valor_cronometro.set("0")
        self.almacen_minas = []
        self.almacen_celdas_sin_minas = []
        self.indicador_de_minas.set(self.cantidad_minas)
        self.caja = [[{'valor': SIMBOLO_CELDAS_VACIAS, "boton": None, "estado": 1, "bandera": 0} 
                      for _ in range(self.largo_eje_x)] for _ in range(self.largo_eje_y)]

        # Iniciar juego
        self.crear_botones()
        self.actualizar_ventana()
        self.insertar_minas()
        self.insertar_numeros()

    def imprimir_caja_consola(self):
        for i in self.caja:
            print("\n-------------------------------------------------------------------------------")
            for j in i:
                print(j['valor'], end=" | ")

if __name__ == '__main__':
    juego = Buscaminas()
    juego.iniciar_juego()