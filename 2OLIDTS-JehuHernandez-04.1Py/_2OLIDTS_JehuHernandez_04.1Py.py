
from typing import List

DEFAULT_ROWS: int = 3
DEFAULT_COLS: int = 3


def read_int(prompt: str) -> int:
    """Lee un entero desde la entrada estándar validando errores."""
    while True:
        try:
            return int(input(prompt))
        except ValueError:
            print("Entrada inválida. Introduzca un número entero.")


def create_matrix(rows: int, cols: int, fill: int = 0) -> List[List[int]]:
    """Crea una matriz de `rows` x `cols` inicializada con `fill`."""
    return [[fill for _ in range(cols)] for _ in range(rows)]


def capture_matrix(rows: int, cols: int) -> List[List[int]]:
    """
    Captura valores enteros para una matriz de tamaño rows x cols.
    Se muestran posiciones en base 1 para mejor experiencia del usuario.
    """
    matrix = create_matrix(rows, cols)
    for r in range(rows):
        for c in range(cols):
            prompt = f"Ingrese entero para la posición (fila {r+1}, columna {c+1}): "
            matrix[r][c] = read_int(prompt)
    return matrix


def format_matrix(matrix: List[List[int]]) -> str:
    """
    Devuelve una representación en texto de la matriz con columnas alineadas.
    """
    if not matrix or not matrix[0]:
        return "<matriz vacía>"

    rows = len(matrix)
    cols = len(matrix[0])

    # ancho por columna según el mayor elemento en esa columna
    col_widths = [
        max(len(str(matrix[r][c])) for r in range(rows))
        for c in range(cols)
    ]

    lines = ["Los valores de la matriz son:"]
    for r in range(rows):
        row_items = [
            f"{matrix[r][c]:>{col_widths[c]}}"
            for c in range(cols)
        ]
        lines.append(" ".join(row_items))
    return "\n".join(lines)


def main() -> None:
    print("Captura de valores a una matriz NxM\n")

    # Permitir al usuario cambiar dimensiones o usar las por defecto
    use_defaults = input(f"Usar tamaño por defecto {DEFAULT_ROWS}x{DEFAULT_COLS}? (s/n): ").strip().lower()
    if use_defaults in ("", "s", "si", "y", "yes"):
        rows, cols = DEFAULT_ROWS, DEFAULT_COLS
    else:
        rows = read_int("Ingrese número de filas (entero positivo): ")
        cols = read_int("Ingrese número de columnas (entero positivo): ")
        if rows <= 0 or cols <= 0:
            print("Filas y columnas deben ser enteros positivos. Usando valores por defecto.")
            rows, cols = DEFAULT_ROWS, DEFAULT_COLS

    matrix = capture_matrix(rows, cols)
    print()
    print(format_matrix(matrix))


if __name__ == "__main__":
    main()