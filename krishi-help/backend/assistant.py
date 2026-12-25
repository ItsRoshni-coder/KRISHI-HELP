from .database import conn
from .config import KEY,MODEL
import re
async def ai_reply(text,language):
    if not KEY: return None
    try:
        import google.generativeai as genai
        genai.configure(api_key=KEY)
        model=genai.GenerativeModel(MODEL)
        prompt=("You are KRISHI-HELP, a careful farmer assistant. Reply in language code "+language+
        ". Use simple spoken words and short practical steps. Never invent live mandi prices, weather, lab readings, pesticide doses, scheme eligibility or deadlines. Ask for missing crop/location details. Warn about chemical/electrical safety. User: "+text)
        return (await model.generate_content_async(prompt)).text
    except Exception as e: return "AI service unavailable: "+str(e)[:120]
def command(text):
    t=text.lower()
    nav={'home':['home','dashboard','ghar','होम'],'soil':['soil','mitti','मिट्टी'],'crops':['crop','fasal','फसल'],'weather':['weather','mausam','मौसम'],'doctor':['doctor','disease','bimari','रोग'],'irrigation':['irrigation','pump','pani','पानी','सिंचाई'],'finance':['finance','expense','kharcha','खर्च'],'mandi':['mandi','market','मंडी'],'calendar':['calendar','कैलेंडर'],'support':['support','help','madad','मदद']}
    for screen,words in nav.items():
        if any(w in t for w in words): return {'type':'navigate','screen':screen}
    if any(w in t for w in ['pump on','motor on','पंप चालू','मोटर चालू','pani chalu','पानी चालू']):
        return {'type':'equipment','name':'Water Pump','is_on':True}
    if any(w in t for w in ['pump off','motor off','पंप बंद','मोटर बंद','pani band','पानी बंद']):
        return {'type':'equipment','name':'Water Pump','is_on':False}
    return None
async def respond(text,language):
    a=command(text)
    if a and a['type']=='equipment':
        c=conn();c.execute('UPDATE equipment SET is_on=? WHERE name=?',(int(a['is_on']),a['name']));c.commit();c.close()
        return {'reply':'पंप की demo स्थिति '+('चालू' if a['is_on'] else 'बंद')+' कर दी गई। ध्यान दें: यह SIMULATOR है, असली मोटर नियंत्रित नहीं हुई।','action':a}
    if a:
        labels={'home':'होम स्क्रीन खोल रहा हूँ।','soil':'मिट्टी की जानकारी खोल रहा हूँ।','crops':'फसल प्रबंधन खोल रहा हूँ।','weather':'मौसम खोल रहा हूँ।','doctor':'फसल डॉक्टर खोल रहा हूँ।','irrigation':'सिंचाई नियंत्रण खोल रहा हूँ।','finance':'खर्च खोल रहा हूँ।','mandi':'मंडी जानकारी खोल रहा हूँ।','calendar':'कैलेंडर खोल रहा हूँ।','support':'किसान सहायता खोल रहा हूँ।'}
        return {'reply':labels[a['screen']],'action':a}
    ans=await ai_reply(text,language)
    return {'reply':ans or 'मैं मौसम, मिट्टी, फसल, रोग, सिंचाई, खर्च और मंडी में मदद कर सकता हूँ। बोलें: “मौसम खोलो”, “मिट्टी खोलो”, “पंप चालू करो”। Open-ended AI के लिए .env में GEMINI_API_KEY जोड़ें।','action':None}
