from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
    allow_credentials=True,
)

DISTRICTS = [
    {"id":1,"name":"Bijapur","state":"Chhattisgarh","lat":18.82,"lng":80.81,
     "road":20,"power":28,"water":19,"telecom":14,"pop":255000},
    {"id":2,"name":"Sheohar","state":"Bihar","lat":26.52,"lng":85.30,
     "road":18,"power":24,"water":21,"telecom":15,"pop":650000},
    {"id":3,"name":"Malkangiri","state":"Odisha","lat":18.35,"lng":81.89,
     "road":22,"power":41,"water":25,"telecom":18,"pop":613000},
    {"id":4,"name":"Pakur","state":"Jharkhand","lat":24.63,"lng":87.84,
     "road":28,"power":35,"water":29,"telecom":22,"pop":900000},
    {"id":5,"name":"Dantewada","state":"Chhattisgarh","lat":18.93,"lng":81.55,
     "road":25,"power":33,"water":22,"telecom":20,"pop":530000},
    {"id":6,"name":"Kiphire","state":"Nagaland","lat":25.98,"lng":94.78,
     "road":15,"power":28,"water":32,"telecom":12,"pop":75000},
    {"id":7,"name":"Nuapada","state":"Odisha","lat":20.83,"lng":82.55,
     "road":35,"power":46,"water":38,"telecom":29,"pop":610000},
    {"id":8,"name":"Nabarangpur","state":"Odisha","lat":19.73,"lng":82.55,
     "road":30,"power":38,"water":33,"telecom":24,"pop":1220000},
    {"id":9,"name":"Mon","state":"Nagaland","lat":26.73,"lng":95.05,
     "road":21,"power":33,"water":28,"telecom":17,"pop":251000},
    {"id":10,"name":"Nandurbar","state":"Maharashtra","lat":21.37,"lng":74.21,
     "road":41,"power":52,"water":45,"telecom":37,"pop":1648000},
]

def calc_score(d):
    return round(d["road"]*0.30 + d["power"]*0.25 +
                 d["water"]*0.25 + d["telecom"]*0.20)

@app.get("/")
def home():
    return {"status": "InfraLens API running"}

@app.get("/districts")
def get_districts():
    result = []
    for d in DISTRICTS:
        score = calc_score(d)
        severity = "critical" if score < 40 else "moderate" if score < 70 else "good"
        result.append({**d, "score": score, "severity": severity})
    return result

@app.get("/district/{id}")
def get_district(id: int):
    d = next((x for x in DISTRICTS if x["id"] == id), None)
    if not d:
        return {"error": "Not found"}
    score = calc_score(d)
    severity = "critical" if score < 40 else "moderate" if score < 70 else "good"
    return {**d, "score": score, "severity": severity}