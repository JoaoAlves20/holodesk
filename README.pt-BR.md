# holodesk

[English](README.md) · **Português**

Um holograma interativo para a sua mesa. O objetivo: pedir um objeto em voz alta, vê-lo aparecer em
luz e mexer nele com as mãos.

![Uma maçã holográfica azul flutuando sobre um anel projetor](docs/screenshots/day-01.png)

**Hoje** ele mostra um objeto 3D girando na tela. Mouse, luvas e voz vêm depois, um passo de cada
vez: veja o [roadmap](ROADMAP.md#português).

## Como rodar

Você precisa do [Node.js](https://nodejs.org) 22 ou mais novo.

```bash
npm install
npm run dev
```

Depois abra o endereço que aparece no terminal, normalmente <http://localhost:5173>.

## As luvas

As mãos serão lidas por duas luvas caseiras. O [manual de montagem](docs/manual-luvas/manual.pdf)
mostra cada peça, cada fio e onde comprar. O circuito e o programa de teste **ainda não foram
montados em hardware real**.

## Como é feito

João Alves decide, Claude escreve o código. Veja o [AI_WORKFLOW.md](AI_WORKFLOW.md) e o
[registro de decisões](DECISIONS.md).

`npm run check` roda lint, formatação, tipos e testes.

## Licença

[MIT](LICENSE)
