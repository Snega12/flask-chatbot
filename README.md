# Scoop · Ice cream chatbot

A Flask and Socket.IO chat app for a small ice cream shop. Customers can tap a suggested topic or type a question. The server matches keywords against a local FAQ and sends the answer back to the requesting browser.

> **You** — Do you offer vegan ice cream?
> **Scoop** — Yes, we offer a selection of vegan ice creams made from plant-based ingredients.

## Demo

[![Watch the Scoop walkthrough](docs/preview.jpg)](https://snega12.github.io/flask-chatbot/)

**[▶ Watch the 19-second demo](https://snega12.github.io/flask-chatbot/)** · [Download MP4](https://github.com/Snega12/flask-chatbot/raw/refs/heads/main/docs/demo.mp4)

Check shop hours, type a question about vegan ice cream and find out where to collect an order.

## Run locally

Use Python 3.10 or newer in the repository root.

```sh
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python app.py
```

Open [the chat](http://127.0.0.1:5000). The browser loads the Socket.IO client from its CDN. No API key or database is needed.

## Try it

Select **Flavors** to see the menu, then ask “What are your hours?” Try a question outside the FAQ to see the fallback. Open another tab to check that conversations stay separate.

The answers live in [IceCreamChatbot](app.py). Matching is case-insensitive and the first matching phrase wins. The app keeps the conversation in the current page and clears it on reload.

## Tests

Run `python -m unittest -v` to check page rendering, FAQ answers, fallback behavior and isolation between two Socket.IO clients.
