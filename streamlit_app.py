import streamlit as st
from src.config import API_KEY
from src.weather_api import AccuWeatherClient, WeatherAPIError
from src.utils import extract_place

st.set_page_config(page_title="Weatherly | Weather Assistant", page_icon="🌤️", layout="wide")
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Manrope:wght@500;600;700;800&display=swap');
html,body,[class*="css"]{font-family:'DM Sans',sans-serif}
.stApp{background:radial-gradient(ellipse at 10% 0%,rgba(104,160,255,.18),transparent 38%),radial-gradient(ellipse at 95% 15%,rgba(93,211,196,.12),transparent 34%),#0b1220;color:#eef4ff}
.block-container{max-width:1120px;padding-top:2.2rem;padding-bottom:3rem}
.hero{font-family:Manrope,sans-serif;font-size:clamp(2.2rem,5vw,3.8rem);font-weight:800;letter-spacing:-.05em;color:#f5f8ff;line-height:1.08}
.sub,.muted{color:#9eacc3}
.eyebrow{color:#8fb7ff;text-transform:uppercase;letter-spacing:.16em;font-size:.72rem;font-weight:700}
.panel{background:linear-gradient(145deg,rgba(29,43,66,.96),rgba(17,27,44,.96));border:1px solid rgba(157,184,226,.14);border-radius:22px;padding:1.4rem 1.5rem;box-shadow:0 18px 55px rgba(0,0,0,.16)}
.temp{font-family:Manrope,sans-serif;font-size:4.8rem;font-weight:800;letter-spacing:-.07em;line-height:1;color:#fff}
.city{font-size:1.35rem;font-weight:700;color:#f5f8ff}
.metric-label{color:#9eacc3;font-size:.78rem;margin-bottom:.35rem}
.metric-value{color:#f5f8ff;font-family:Manrope,sans-serif;font-size:1.45rem;font-weight:700}
div[data-testid="stTextInput"] input{background:#121e31;border:1px solid #31445f;border-radius:12px;color:#f5f8ff}
.stButton button,div[data-testid="stFormSubmitButton"] button{border-radius:12px;border:0;background:linear-gradient(100deg,#5b8cff,#61c7d8);color:#071323;font-weight:800;min-height:2.8rem}
footer,#MainMenu{visibility:hidden}
</style>
""", unsafe_allow_html=True)

def fmt(item):
    if not isinstance(item, dict) or item.get("Value") is None:
        return "—"
    return f'{item["Value"]:g} {item.get("Unit", "")}'.strip()

def weather_icon(desc):
    d = (desc or "").lower()
    if "thunder" in d or "storm" in d: return "⛈️"
    if "rain" in d or "shower" in d: return "🌧️"
    if "snow" in d or "ice" in d: return "❄️"
    if "cloud" in d: return "☁️"
    if "fog" in d or "haze" in d: return "🌫️"
    if "sun" in d or "clear" in d: return "☀️"
    return "🌤️"

st.markdown('<div class="eyebrow">ACCUWEATHER · LIVE CONDITIONS</div>', unsafe_allow_html=True)
st.markdown('<div class="hero">Weather, at a glance.</div>', unsafe_allow_html=True)
st.markdown('<div class="sub">A conversational weather assistant. Ask about any city around the world.</div>', unsafe_allow_html=True)
st.write("")
with st.form("weather_search"):
    a,b = st.columns([5,1])
    with a:
        prompt = st.text_input("Weather search", placeholder="e.g. What is the weather in Lucknow?", label_visibility="collapsed")
    with b:
        submitted = st.form_submit_button("Search", use_container_width=True)
st.caption('Try: “Weather in Tokyo” · “How hot is it in London?” · “Temperature in New Delhi”')

if submitted:
    place = extract_place(prompt) if prompt else None
    if not place and prompt.strip():
        place = prompt.strip()
    if not place:
        st.warning("Enter a city or a weather question.")
    elif not API_KEY:
        st.error("API key not configured. Add ACCUWEATHER_API_KEY to your .env file.")
    else:
        with st.spinner(f"Fetching current conditions for {place}…"):
            try:
                st.session_state["weather_result"] = AccuWeatherClient().get_weather(place)
            except WeatherAPIError as e:
                st.error(str(e))
            except Exception:
                st.error("Unexpected error. Please try again.")

result = st.session_state.get("weather_result")
if result:
    loc, w = result["location"], result["conditions"]
    city = loc.get("LocalizedName", "Unknown location")
    sub = ", ".join(x for x in [loc.get("AdministrativeArea",{}).get("LocalizedName",""),loc.get("Country",{}).get("LocalizedName","")] if x)
    desc = w.get("WeatherText", "Current conditions")
    t = w.get("Temperature",{}).get("Metric",{})
    feels = w.get("RealFeelTemperature",{}).get("Metric",{})
    humidity = w.get("RelativeHumidity")
    wind = w.get("Wind",{}).get("Speed",{}).get("Metric",{})
    visibility = w.get("Visibility",{}).get("Metric",{})
    uv = w.get("UVIndex")
    st.write("")
    st.markdown('<div class="eyebrow">CURRENT WEATHER</div>', unsafe_allow_html=True)
    left,right = st.columns([1.2,1])
    with left:
        st.markdown('<div class="panel">', unsafe_allow_html=True)
        st.markdown(f'<div class="muted">NOW IN</div><div class="city">{city}</div><div class="muted">{sub}</div><div style="display:flex;align-items:center;gap:1rem;margin:1.3rem 0 .7rem"><span style="font-size:4rem">{weather_icon(desc)}</span><span class="temp">{fmt(t)}</span></div><div style="font-size:1.08rem;font-weight:600;color:#e8f0ff">{desc}</div><div class="muted" style="margin-top:.35rem">Feels like {fmt(feels)}</div>', unsafe_allow_html=True)
        obs = w.get("LocalObservationDateTime")
        if obs: st.markdown(f'<div class="muted" style="font-size:.75rem;margin-top:1.2rem">Local observation: {obs}</div>', unsafe_allow_html=True)
        st.markdown('</div>', unsafe_allow_html=True)
    with right:
        st.markdown('<div class="panel">', unsafe_allow_html=True)
        st.markdown('<div style="font-weight:700;font-size:1.05rem;margin-bottom:1rem">Weather details</div>', unsafe_allow_html=True)
        items = [("💧","Humidity",f"{humidity}%" if humidity is not None else "—"),("💨","Wind speed",fmt(wind)),("👁️","Visibility",fmt(visibility)),("☀️","UV index",str(uv) if uv is not None else "—")]
        for i in (0,2):
            c1,c2 = st.columns(2)
            for col,item in zip((c1,c2),items[i:i+2]):
                with col:
                    st.markdown(f'<div style="padding:.6rem 0 1rem"><div style="font-size:1.2rem">{item[0]}</div><div class="metric-label">{item[1]}</div><div class="metric-value">{item[2]}</div></div>',unsafe_allow_html=True)
        st.markdown('</div>', unsafe_allow_html=True)
    st.caption("Current observations supplied by AccuWeather. Data availability depends on your API plan.")
else:
    st.write("")
    st.markdown('<div class="panel" style="text-align:center;padding:2.5rem 1rem"><div style="font-size:2.5rem">🌍</div><div style="font-size:1.2rem;font-weight:700;color:#f5f8ff;margin:.5rem">Your next destination, decoded.</div><div class="muted">Search for a city above to see its latest weather conditions.</div></div>',unsafe_allow_html=True)
st.markdown('<div style="text-align:center;color:#70819b;font-size:.75rem;margin-top:2.5rem">WEATHERLY · POWERED BY ACCUWEATHER</div>',unsafe_allow_html=True)
