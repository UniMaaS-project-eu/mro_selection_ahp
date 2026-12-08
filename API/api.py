import os
import requests
import time
import logging
import numpy as np

logger = logging.getLogger('uvicorn.error')
logger.setLevel(logging.DEBUG)
DATA_URL = os.environ["DATA_URL"]
AHP_URL = os.environ["AHP_URL"]

def fetch_data():
    start = time.time()
    logger.debug(f"datafetch_time {time.time()-start}")
    return res.json()
from fastapi import FastAPI, HTTPException,Body
def ahp(alternatives,preferences):
    start = time.time()
    payload = {}
    payload["alternatives"] = alternatives
    payload["preferences"] = preferences
    res = requests.post(AHP_URL+"mcdm_api/alternatives",json=payload)
    selection =  res.json()       
    #logger.debug(selection) 
    logger.debug(f"ahp_time {time.time()-start}")
    return selection

def run_ahp(alternatives,preferences):
    res = {}
    selection = ahp(alternatives,preferences)

    try:
            #selection = lternatives[material][ahp(alternatives[material],preferences[i])]
            res = {"mroID" : selection["best_alternative"]["mroID"]}
    except:
            return {"RESULT":"ERROR","RESPONSE":selection}

    return res
def run_ahp_full(alternatives,preferences):
    res = {}

    selection = ahp(alternatives,preferences)


    res[material] = selection#{"MaterialID" : selection["best_alternative"]["materialID"],"mroID" : selection["best_alternative"]["mroID"]}
    return res


# def get_top_n_alternatives(data, n=3):
#     results = []

#     for material, details in data.items():

#         scores = details["overall_rank"]["rrv"]

#         # Get indices sorted by descending AHP score
#         top_indices = np.argsort(scores)[::-1][:n]

#         # Convert numpy.int64 values to native Python integers
#         results.append(top_indices.tolist())

#     return results
    # return res
# def profile_mapping(l,profiles):
#     npprofiles = [np.array(i) for i in profiles]
#     a = np.array(l)
#     m_prof = None
#     m_dist = 9999999999
#     for p in npprofiles:
#         dist=  np.linalg.norm(a-p)
#         if dist<= m_dist:
#             m_dist = dist
#             m_prof = p
#     logger.debug(f"{a} -> {m_prof.tolist()}")

#     return list(m_prof)

app = FastAPI(title="Framework API")
@app.get("/data", summary="Get all alternatives with mro scores")
def get_alternatives():
    try:
        return fetch_data()
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.get("/select_mro", summary="Get mro selection ")
def get_mro_by_type():
    try:
        data = fetch_data()
        recommended = [0.35,0.15,0.35,0.15]
        selection = run_ahp(data,list(data.keys()),recommended)
        return selection
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/order/custom", summary="Execute order, with preferences as numerical weights")

async def manage_order(order: dict = Body(...)):
    try:
        logger.debug(f"Order-Custom")
        start = time.time()
        preferences = order.get("preferences")
        data = fetch_data()
           
        selection = run_ahp(data,preferences)
        return selection
        logger.debug(f"Total  {time.time()-start}")

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))



@app.post("/order/simple", summary="Execute order, with preferences as natural language descriptors")

async def manage_order(order: dict = Body(...)):
    try:
        logger.debug(f"Order-Simple")
        start = time.time()
        intent_map = {
            "balanced":[0.25,0.25,0.25],
            "cost":[0.1,0.1,0.7],
            "quality":[0.7,0.1,0.1],
            "social":[0.1,0.7,0.1],
            "recommended":[0.35,0.15,0.35]
        }
        # materials = order.get("materials", [])
        preferences = order.get("preferences")
        data = fetch_data()
           
        selection = run_ahp(data,materis,preferences)
        logger.debug(f"Total  {time.time()-start}")
        
        return selection
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/ahp/simple", summary="Execute order, with preferences as natural language descriptors")

async def manage_order(order: dict = Body(...)):
    try:
        logger.debug(f"Order-Simple")
        start = time.time()
        intent_map = {
            "balanced":[0.25,0.25,0.25],
            "cost":[0.1,0.1,0.7],
            "quality":[0.7,0.1,0.1],
            "social":[0.1,0.7,0.1],
            "recommended":[0.35,0.15,0.35]
        }
        # materials = order.get("materials", [])
        preferences = order.get("preferences")
        data = fetch_data()
           
        selection = run_ahp_full(data,preferences)
        logger.debug(f"Total(AHP)  {time.time()-start}")
        
        return selection
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

# @app.post("/ahp/vector", summary="Execute order, with preferences as vector")
# async def manage_order(order: dict = Body(...)):
#     try:
#         logger.debug(f"Framework Order")
#         start = time.time()
#         profiles = [
#             [0.3,0.1,0.5,0.1],
#             [0.1,0.3,0.5,0.1],
#             [0.1,0.1,0.7,0.1],
#             [0.3,0.3,0.4,0.3],
#             [0.5,0.2,0.1,0.2],
#             [0.2,0.5,0.1,0.2],
#             [0.3,0.3,0.1,0.3],
#             [0.25,0.25,0.25,0.25],
#             [0.1,0.1,0.1,0.7]

#         ]
#         materials = order.get("materials", [])
#         pref_vectors =  order.get("pref_vectors",[])
#         alts = int(order.get("alt_number"))
#         data = fetch_data()

#         preferences = [profile_mapping(i,profiles) for i in pref_vectors]
#         results_all = run_ahp_full(data,preferences)
#         # logger.debug(f"Total(AHP)  {time.time()-start}")
#         selection = [[data[m][j] for j in i] for m,i in zip(materials,get_top_n_alternatives(results_all,alts))]
#         return selection
#     except Exception as e:
#         raise HTTPException(status_code=500, detail=str(e))







@app.get("/health")
def health():
    return {"status": "ok"}
