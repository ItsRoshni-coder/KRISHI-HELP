from fastapi import FastAPI,UploadFile,File,HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel,Field
import httpx
from .database import init,conn
from .assistant import respond
from .config import KEY,MODEL
app=FastAPI(title='KRISHI-HELP API',version='1.0')
app.add_middleware(CORSMiddleware,allow_origins=['*'],allow_methods=['*'],allow_headers=['*'])
@app.on_event('startup')
def startup(): init()
class Expense(BaseModel):
    category:str=Field(min_length=1); amount:float=Field(gt=0); note:str=''
class Crop(BaseModel):
    crop_name:str=Field(min_length=1); sowing_date:str|None=None; area_acres:float=0; notes:str=''
class Soil(BaseModel):
    ph:float|None=None; nitrogen:float|None=None; phosphorus:float|None=None; potassium:float|None=None; organic_carbon:float|None=None; notes:str=''
class Activity(BaseModel):
    title:str; due_date:str|None=None
class Toggle(BaseModel): is_on:bool
@app.get('/api/health')
def health(): return {'status':'ok','app':'KRISHI-HELP'}
@app.get('/api/weather')
async def weather(lat:float=23.99,lon:float=85.36):
    try:
        async with httpx.AsyncClient(timeout=12) as h:
            r=await h.get('https://api.open-meteo.com/v1/forecast',params={'latitude':lat,'longitude':lon,'current':'temperature_2m,relative_humidity_2m,precipitation,wind_speed_10m','timezone':'auto'})
            r.raise_for_status();return r.json()
    except Exception as e: raise HTTPException(502,'Weather service unavailable: '+str(e)[:100])
@app.get('/api/crops')
def crops():
    c=conn();r=[dict(x) for x in c.execute('SELECT * FROM crops ORDER BY id DESC')];c.close();return r
@app.post('/api/crops')
def add_crop(x:Crop):
    c=conn();q=c.execute('INSERT INTO crops(crop_name,sowing_date,area_acres,notes) VALUES(?,?,?,?)',(x.crop_name,x.sowing_date,x.area_acres,x.notes));c.commit();c.close();return {'id':q.lastrowid}
@app.get('/api/expenses')
def expenses():
    c=conn();r=[dict(x) for x in c.execute('SELECT * FROM expenses ORDER BY id DESC')];c.close();return r
@app.post('/api/expenses')
def add_expense(x:Expense):
    c=conn();q=c.execute('INSERT INTO expenses(category,amount,note) VALUES(?,?,?)',(x.category,x.amount,x.note));c.commit();c.close();return {'id':q.lastrowid}
@app.get('/api/equipment')
def equipment():
    c=conn();r=[dict(x) for x in c.execute('SELECT * FROM equipment')];c.close();return r
@app.post('/api/equipment/{eid}')
def toggle(eid:int,x:Toggle):
    c=conn();q=c.execute('UPDATE equipment SET is_on=? WHERE id=?',(int(x.is_on),eid));c.commit();c.close()
    if not q.rowcount: raise HTTPException(404,'Device not found')
    return {'mode':'SIMULATOR','is_on':x.is_on}
@app.post('/api/soil')
def save_soil(x:Soil):
    c=conn();q=c.execute('INSERT INTO soil(ph,nitrogen,phosphorus,potassium,organic_carbon,notes) VALUES(?,?,?,?,?,?)',(x.ph,x.nitrogen,x.phosphorus,x.potassium,x.organic_carbon,x.notes));c.commit();c.close();return {'id':q.lastrowid}
@app.get('/api/soil')
def soils():
    c=conn();r=[dict(x) for x in c.execute('SELECT * FROM soil ORDER BY id DESC')];c.close();return r
@app.get('/api/activities')
def activities():
    c=conn();r=[dict(x) for x in c.execute('SELECT * FROM activities ORDER BY id DESC')];c.close();return r
@app.post('/api/activities')
def add_activity(x:Activity):
    c=conn();q=c.execute('INSERT INTO activities(title,due_date) VALUES(?,?)',(x.title,x.due_date));c.commit();c.close();return {'id':q.lastrowid}
@app.post('/api/assistant')
async def assistant(payload:dict):
    text=payload.get('text','').strip()
    if not text: raise HTTPException(400,'Message required')
    return await respond(text,payload.get('language','hi'))
@app.post('/api/crop-doctor')
async def crop_doctor(file:UploadFile=File(...),language:str='hi'):
    data=await file.read()
    if len(data)>8*1024*1024: raise HTTPException(413,'Image must be under 8 MB')
    if not KEY: return {'available':False,'message':'AI vision is not configured. Add GEMINI_API_KEY in .env; no diagnosis has been generated.'}
    try:
        import google.generativeai as genai
        genai.configure(api_key=KEY);m=genai.GenerativeModel(MODEL)
        out=await m.generate_content_async(['Carefully assess this crop leaf photo. Reply in '+language+'. Give possible causes, not a definitive diagnosis. Do not invent confidence or pesticide dosage. Give safe next steps and suggest local expert confirmation.',{'mime_type':file.content_type or 'image/jpeg','data':data}])
        return {'available':True,'assessment':out.text}
    except Exception as e: return {'available':False,'message':'Image analysis failed: '+str(e)[:160]}
@app.get('/api/mandi/status')
def mandi(): return {'connected':False,'message':'Verified Agmarknet/data.gov.in feed not configured. No sample rates are displayed.'}
@app.get('/api/support')
def support(): return {'resources':[{'name':'Kisan Call Centre','phone':'1800-180-1551'},{'name':'PM-KISAN','url':'https://pmkisan.gov.in/'},{'name':'Soil Health Card','url':'https://soilhealth.dac.gov.in/'}]}
