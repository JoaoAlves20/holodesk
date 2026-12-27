# holodesk

**English** · [Português](README.pt-BR.md)

An interactive hologram for your desk. The goal: ask for an object out loud, see it appear in
light, and move it with your hands.

![A blue holographic apple floating above a projector ring](docs/screenshots/day-01.png)

**Today** it shows one 3D object turning on screen. Mouse, gloves and voice come next, one step at
a time: see the [roadmap](ROADMAP.md).

## Run it

You need [Node.js](https://nodejs.org) 22 or newer.

```bash
npm install
npm run dev
```

Then open the address shown in the terminal, usually <http://localhost:5173>.

## The gloves

The hands will be read by two home-made gloves. The
[assembly manual](docs/manual-luvas/manual.pdf) (in Portuguese) shows every part, every wire and
where to buy them in Brazil. The circuit and its test sketch have **not been built on real hardware
yet**.

## How it is made

João Alves decides, Claude writes the code. See [AI_WORKFLOW.md](AI_WORKFLOW.md) and the
[decision log](DECISIONS.md).

`npm run check` runs lint, formatting, types and tests.

## License

[MIT](LICENSE)
