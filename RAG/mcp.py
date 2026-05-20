from fastapi import FastAPI
import google.generativeai as genai
import json
import requests


app = FastAPI()

genai.configure(api_key="AIzaSyD7TM-h8iukt9oBCOWzOTdpmh7OllY9Zts")

model=genai.GenerativeModel("gemini-flash-lite-latest")

def get_coordinates(city):
    url= (f"https://geocoding-api.open-meteo.com/v1/search?name={city}&count=1&language=en")
    res = requests.get(url,verify=False)
    data = res.json()
    latitudes = data["results"][0]["latitude"]
    longtitudes = data["results"][0]["longitude"]
    return{
      "latitudes"  : latitudes,
      "longtitudes" :longtitudes
    }

def get_weather(lat,long):
   print("function called")
   url = (f"https://api.open-meteo.com/v1/forecast?latitude={lat}&longitude={long}&current_weather=true")
   res = requests.get(url,verify=False)
   data = res.json()
   temperature = data ["current_weather"]["temperature"]
   windspeed = data ["current_weather"]["windspeed"]
   return{
      "temperature":temperature,
      "windspeed"  :windspeed
   }







@app.get("/")
def home():
#   coor=  get_coordinates("chennai")
#   weather= get_weather(coor["latitudes"],coor["longtitudes"])
#   print(weather)
  return{
        "message":"Welcome to RAGA Sree API"
    }


@app.post("/query")
def chat(prompt:str):
    prompts =f"""
      based on user input,if weather info is needed
      return only valid json
      {{
      tool:weather,
      city: city_name
      }}

      if weather info not required, then return
        {{
        tool:none
        }}

        user input:{prompt}
    """
    llm = model.generate_content(prompts)

    llm_res = json.loads(llm.text)
    if llm_res["tool"] == "weather":
     coor=  get_coordinates(llm_res["city"])
     weather= get_weather(coor["latitudes"],coor["longtitudes"])
     weather_prompt = f"""
      based on weather data given, write short  a paragraph
      weather_data:{weather}
     """

     weather_llm = model.generate_content(weather_prompt)
     return{
        "weather":weather_llm.text
        }
    else:
       llm = model.generate_content(prompt)
       return {
          "response": llm.text
       }


