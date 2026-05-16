from fastapi import FastAPI
import random

app= FastAPI()

quotes = [
	"Keep building.",
	" Ship fast, improve later.",
	" Small steps beat no steps.",
	" Code. Break. Learn. Repeat."
]

@app.get("/")
def home():
	return {"message": "Quote API running"}

@app.get("/quote")
def get_quote():
	return {"quote": random.choice(quotes)}
