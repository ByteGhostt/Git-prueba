import unicodedata


def limpiar_texto(texto: str) -> str:
  # Quita tildes y convierte a minúsculas
  normalizado = unicodedata.normalize("NFD", texto.lower())
  sin_tildes = "".join(
      c for c in normalizado if unicodedata.category(c) != "Mn"
  )
  # Conserva solo letras y números
  return "".join(c for c in sin_tildes if c.isalnum())


def es_palindromo(texto: str) -> bool:
  limpio = limpiar_texto(texto)
  izquierda = 0
  derecha = len(limpio) - 1

  while izquierda < derecha:
    if limpio[izquierda] != limpio[derecha]:
      return False
    izquierda += 1
    derecha -= 1

  return True


entrada = input("Escribe una palabra o frase: ")

if es_palindromo(entrada):
  print("Es un palíndromo.")
else:
  print("No es un palíndromo.")
