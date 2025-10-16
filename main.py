# 16/10/2025

class nodo:
    def __init__(self, valor): 
        self.valor = valor 
        self.izquierdo = None
        self.derecho = None

def recorrido_inorder (nodo):
    if nodo: 
        recorrido_inorder(nodo.izquierdo)
        print(nodo.valor)
        recorrido_inorder(nodo.derecho)


def recorrido_preorder (nodo): 
    if nodo:
        print(nodo.valor)
        recorrido_preorder(nodo.izquierdo)
        recorrido_preorder(nodo.derecho)


def recorrido_postorder (nodo):
    if nodo: 
        recorrido_postorder(nodo.izquierdo)
        recorrido_postorder(nodo.derecho)
        print(nodo.valor)

#crar árbol
raiz = nodo(1)
raiz.izquierdo = nodo(2)
raiz.derecho = nodo(3)
raiz.izquierdo.izquierdo = nodo(4)
raiz.izquierdo.derecho = nodo(5)
raiz.derecho.izquierdo = nodo(6)

#Recorrer arbol inorder  (4, 2, 5, 1, 6, 3)
print("Recorrido en inorder:")
recorrido_inorder(raiz)

#Recorrer arbol preorder (1, 2, 4, 5, 3, 6)
print("Recorrido en preorder:")
recorrido_preorder(raiz)

#Recorrer arbol postoder (4, 5, 2, 6, 3, 1)
print("Recorrido en postorder:")
recorrido_postorder(raiz)

