"""OSM territory research; context only."""
from datetime import datetime, timezone
import requests, math
HEADERS={"User-Agent":"FCINMOBILIARIOS-BOT03/0.2"}
GROUPS={"Transporte":{"public_transport":"station|stop_position|platform","railway":"station|halt|tram_stop","highway":"bus_stop"},"Educación":{"amenity":"school|college|university|kindergarten"},"Salud":{"amenity":"hospital|clinic|doctors|dentist|pharmacy"},"Comercio y servicios":{"shop":"supermarket|convenience|mall|department_store","amenity":"bank|post_office"},"Áreas verdes":{"leisure":"park|playground|sports_centre","landuse":"grass|recreation_ground"}}
def geocode_address(address,commune="",region="",country="Chile"):
 q=", ".join(x for x in [address,commune,region,country] if x)
 r=requests.get("https://nominatim.openstreetmap.org/search",params={"q":q,"format":"json","limit":1},headers=HEADERS,timeout=20);r.raise_for_status();d=r.json()
 return {"latitude":float(d[0]["lat"]),"longitude":float(d[0]["lon"]),"display_name":d[0]["display_name"]} if d else None
def dist(a,b,c,d):
 p1,p2=math.radians(a),math.radians(c);dp=math.radians(c-a);dl=math.radians(d-b);x=math.sin(dp/2)**2+math.cos(p1)*math.cos(p2)*math.sin(dl/2)**2
 return 2*6371*math.asin(math.sqrt(x))
def research_territory(latitude,longitude,radius_m=1500):
 lat,lon=float(latitude),float(longitude);clauses=[]
 for group,items in GROUPS.items():
  for key,values in items.items():
   for value in values.split("|"):
    clauses.extend([f'node(around:{radius_m},{lat},{lon})["{key}"="{value}"];',f'way(around:{radius_m},{lat},{lon})["{key}"="{value}"];'])
 query="[out:json][timeout:35];("+ "".join(clauses)+");out center tags;"
 r=requests.post("https://overpass-api.de/api/interpreter",data={"data":query},headers=HEADERS,timeout=45);r.raise_for_status();rows=[]
 for e in r.json().get("elements",[]):
  t=e.get("tags",{});la=e.get("lat") or (e.get("center") or {}).get("lat");lo=e.get("lon") or (e.get("center") or {}).get("lon")
  if la is None or lo is None:continue
  cat=next((g for g,items in GROUPS.items() if any(t.get(k) in v.split("|") for k,v in items.items())),"Otro")
  rows.append({"category":cat,"name":t.get("name") or t.get("brand") or "Sin nombre","distance_km":round(dist(lat,lon,float(la),float(lo)),3),"type":e.get("type"),"id":e.get("id"),"latitude":la,"longitude":lo,"tags":t})
 rows=list({(x["type"],x["id"]):x for x in rows}.values());rows.sort(key=lambda x:x["distance_km"]);summary={}
 for g in GROUPS:
  q=[x for x in rows if x["category"]==g];summary[g]={"count":len(q),"nearest_km":q[0]["distance_km"] if q else None,"nearest_name":q[0]["name"] if q else None}
 return {"source":"OpenStreetMap/Overpass","date":datetime.now(timezone.utc).isoformat(),"radius_m":radius_m,"summary":summary,"places":rows,"limitations":["OSM community data; completeness varies.","Distances are contextual, not automatic price adjustments."]}
