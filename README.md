# 🧮 Calculadora em Python

Uma calculadora de mesa com interface gráfica, feita só com o `tkinter`, que já vem com o Python. Não precisa instalar nada!

![Calculadora mostrando o resultado de uma conta](preview.png)

## O que ela faz

- Soma, subtração, multiplicação e divisão
- Contas em sequência: `2 + 3 × 4 =` dá `20`, porque ela resolve na ordem em que você digita, igual a uma calculadora simples
- Porcentagem (divide o número por 100) e troca de sinal
- Mostra `Erro` ao dividir por zero, em vez de travar
- Funciona com o mouse e com o teclado

## Como rodar

```
python calculadora.py
```

| Tecla | O que faz |
|---|---|
| `0` a `9`, `.` ou `,` | digita o número |
| `+` `-` `*` `/` `%` | operações |
| `Enter` ou `=` | resultado |
| `Backspace` | apaga o último dígito |
| `Esc` | limpa tudo |

## Como o código funciona

1. **`calcular()`** faz a matemática: recebe dois números e a operação.
2. **`Calculadora`** é a memória: lembra o que está no visor e a conta pela metade.
3. **`criar_janela()`** desenha os botões e avisa a calculadora quando um deles é clicado.

**Conceitos usados:** funções, classes, listas dentro de listas, `for` aninhado, `try/except` e eventos.

## Desafios para continuar

- [ ] Botão de raiz quadrada
- [ ] Histórico das últimas contas
- [ ] Tema claro
