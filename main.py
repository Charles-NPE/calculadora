from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
import math

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/sumar")
def sumar(a: float, b: float):
    return {"resultado": a + b}

@app.get("/restar")
def restar(a: float, b: float):
    return {"resultado": a - b}

@app.get("/multiplicar")
def multiplicar(a: float, b: float):
    return {"resultado": a * b}

@app.get("/dividir")
def dividir(a: float, b: float):
    if b == 0:
        raise HTTPException(status_code=400, detail="No se puede dividir por cero")
    return {"resultado": a / b}

@app.get("/potencia")
def potencia(base: float, exponente: float):
    return {"resultado": math.pow(base, exponente)}

@app.get("/raiz")
def raiz(numero: float, indice: float = 2):
    if numero < 0 and indice % 2 == 0:
        raise HTTPException(status_code=400, detail="No se puede calcular raíz par de número negativo")
    return {"resultado": math.pow(numero, 1/indice)}

@app.get("/seno")
def seno(angulo: float):
    return {"resultado": math.sin(math.radians(angulo))}

@app.get("/coseno")
def coseno(angulo: float):
    return {"resultado": math.cos(math.radians(angulo))}

@app.get("/tangente")
def tangente(angulo: float):
    return {"resultado": math.tan(math.radians(angulo))}

@app.get("/logaritmo")
def logaritmo(numero: float, base: float = 10):
    if numero <= 0:
        raise HTTPException(status_code=400, detail="El número debe ser positivo")
    if base <= 0 or base == 1:
        raise HTTPException(status_code=400, detail="La base debe ser positiva y diferente de 1")
    return {"resultado": math.log(numero, base)}

@app.get("/factorial")
def factorial(n: int):
    if n < 0:
        raise HTTPException(status_code=400, detail="El factorial no está definido para números negativos")
    if n > 20:
        raise HTTPException(status_code=400, detail="Número demasiado grande para calcular factorial")
    return {"resultado": math.factorial(n)}

@app.get("/modulo")
def modulo(a: float, b: float):
    if b == 0:
        raise HTTPException(status_code=400, detail="No se puede calcular módulo con divisor cero")
    return {"resultado": a % b}

@app.get("/absoluto")
def absoluto(numero: float):
    return {"resultado": abs(numero)}

@app.get("/redondear")
def redondear(numero: float, decimales: int = 0):
    return {"resultado": round(numero, decimales)}
