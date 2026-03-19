reservadas = {"if", "else", "while", "for", "return", "int", "System", "out", "print", "public", "class"}

codigo_texto = """
public class StarRectangle {
    public void printRectangle(int n) {
        for (int i = 0; i < n; i++) {
            for (int j = 0; j < n; j++) {
                System.out.print(" * ");
            }
            System.out.println();
        }
    }
    public void printBottonLeftTriangle(int n) {
        for (int i = 0; i < n; i++) {
            for (int j = 0; j <= i; j++) {
                System.out.print(" * ");
            }
            System.out.println();
        }
    }
    public void printTopRightTriangle(int n) {
        for (int i = 0; i < n; i++) {
            for (int j = 0; j < n; j++) {
                if (j < i)
                    System.out.print(" ");
                else
                    System.out.print(" * ");
            }
            System.out.println();
        }
    }
}
"""

import re
palavras_extraidas = set(re.findall(r'\b[a-zA-Z_]\w*\b', codigo_texto))

comandos_encontrados = palavras_extraidas.intersection(reservadas)
identificadores_usuarios = palavras_extraidas.difference(reservadas)

print("Palavras Reservadas Identificadas:")
print(comandos_encontrados)

print("\nPossíveis Identificadores (Variáveis/Métodos):")
print(identificadores_usuarios)