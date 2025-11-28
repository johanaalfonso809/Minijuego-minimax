import random
import os

matriz= [['.' for _ in range(5)]  for _ in range(5)]

def limpiar_pantalla():
    os.system('cls')

#definir salidad S= salidad
matriz[4][4]='S'
   
# #definir movimientos Arriba,abajo,izquierda,derecha (x,y)
#posibles movimientos de 4 dimensiones
movimientos= {'DE':(0,1), #derecha
              'AB':(1,0), #abajo
               'IZ':(0,-1),#izquierda
              'AR':(-1,0)} #arriba

nuevo_movimientos=[]

#Genero los movimientos aleatorios en forma de lista
for movimiento in movimientos.values():
   x,y= movimiento
   xinicio= random.randint(0,4)
   yinicio= random.randint(0,4)

   nueva_x= xinicio + x
   nueva_y= yinicio + y

   if (0<= nueva_x<=4) and (0<= nueva_y<=4):
      nuevo_movimientos.append((nueva_x, nueva_y))

g_x, g_y= random.choice(nuevo_movimientos)
matriz[g_x][g_y]= 'G'
#Para que no coicidan los posiciones
while True:
   r_x,r_y= random.choice(nuevo_movimientos)
   if (g_x,g_y) != (r_x,r_y):
      matriz[r_x][r_y]='R'
      break

#----funcion distancia----
def manhattan(g_x,g_y, r_x,r_y):
   distancia= abs(g_x- r_x) + abs(g_y-r_y)
   return distancia  

#---funcion utilidad---
def utilidad(g_x,g_y,r_x,r_y):
   if (g_x,g_y)==(r_x,r_y):
      return 1000
   if matriz[r_x][r_y]=='S':
      return -1000
   return -manhattan(g_x,g_y,r_x,r_y)

#-------MINIMAX------

movs = [(0,1),(1,0),(0,-1),(-1,0)]  # movimientos del gato

def minimax(gx, gy, rx, ry, profundidad, max_turno):
    if (gx, gy) == (rx, ry):
        return 1000
    if matriz[rx][ry] == 'S':
        return -1000
    if profundidad == 0: 
        return -manhattan(gx, gy, rx, ry)

    if max_turno:  # turno del gato (MAX)
        mejor = float('-inf')
        for dx, dy in movs:
            nx= gx + dx
            ny= gy + dy
            if (0 <= nx <= 4) and (0 <= ny <= 4):
                valor = minimax(nx, ny, rx, ry, profundidad - 1, False)
                mejor = max(mejor, valor)
        return mejor
    else:          # turno del ratón (MIN)
        peor = float('inf')
        for dx, dy in movs:
            nx= rx + dx
            ny= ry + dy
            if (0 <= nx <= 4) and (0 <= ny <= 4):
                valor = minimax(gx, gy, nx, ny, profundidad - 1, True)
                peor = min(peor, valor)
        return peor

def mejor_movimiento_gato(gx, gy, rx, ry):
    mejor_valor = float('-inf')
    mejor_mov = (gx, gy)

    for dx, dy in movs:
        nx, ny = gx + dx, gy + dy
        if 0 <= nx <= 4 and 0 <= ny <= 4:
            valor = minimax(nx, ny, rx, ry, 4, False) 
            if valor > mejor_valor:
                mejor_valor = valor
                mejor_mov = (nx, ny)

    return mejor_mov

#---BUCLE  DONDE EL RATÓN SE MUEVE----
turnos= 0

while True:
    limpiar_pantalla() 
    #mostrar matriz
    for fila in matriz:
        print("   ".join(fila)) 

    mov= input('ingrese movimiento DE,AB,IZ,AR: ')
    if mov not in movimientos:
        print("Movimiento inválido")  
        continue 

    dx, dy= movimientos[mov]
    nueva_x= r_x + dx
    nueva_y= r_y + dy 

    #no salga del rango
    if (0<= nueva_x<=4) and (0<= nueva_y<=4):
       if matriz[nueva_x][nueva_y]== 'G':
           print('El gato te atrapo')
           break
       matriz[r_x][r_y]= '.' #borrar posicion anterior
       r_x, r_y= nueva_x,nueva_y #actualiza posicion

       #si la R posicion es igual S Gana

       if matriz[nueva_x][nueva_y]== 'S':
          print('saliste del laberinto')
          break
       matriz[r_x][r_y]= 'R'
       turnos= turnos+1
       if turnos>= 13:
           print('el raton escapo')
           break
    

       # MOVIMIENTO DEL GATO USANDO MINIMAX
       if matriz[g_x][g_y] == 'S':
           matriz[g_x][g_y] = 'S'
      

       matriz[g_x][g_y] = '.' 

       g_x, g_y = mejor_movimiento_gato(g_x, g_y, r_x, r_y)

       # si el gato atrapa al ratón
       if (g_x, g_y) == (r_x, r_y):
            matriz[g_x][g_y] = 'G'
            for fila in matriz:
                print("   ".join(fila))
            print("El gato atrapó al ratón")
            break

       matriz[g_x][g_y] = 'G'

    else:
       print('saliste del rango')



   





         


