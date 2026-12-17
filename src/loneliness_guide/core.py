
"""Loneliness Guide core: small activities matched to energy/social appetite.
Not therapy or diagnosis; does not replace a qualified professional."""
DEMO={"energy":2,"social":2,"activities":[
 {"name":"Tea by the window","setting":"indoor","energy":1,"social":0,"minutes":15,"done":True},
 {"name":"Walk around the block","setting":"outdoor","energy":2,"social":1,"minutes":25,"done":False},
 {"name":"Video call family","setting":"online","energy":2,"social":3,"minutes":35,"done":True},
 {"name":"Community class","setting":"outdoor","energy":3,"social":3,"minutes":60,"done":False},
 {"name":"Write in a journal","setting":"indoor","energy":1,"social":0,"minutes":20,"done":False},
 {"name":"Online book club","setting":"online","energy":2,"social":2,"minutes":45,"done":False}]}
def analyze(data):
    acts=data.get("activities") if isinstance(data,dict) else None
    if not acts: raise ValueError('no activities: expected {"activities":[...]}')
    energy=int(data.get("energy",2)); social=int(data.get("social",2))
    done=[a for a in acts if a.get("done")]
    by={}
    for a in acts: by[a.get("setting","indoor")]=by.get(a.get("setting","indoor"),0)+1
    rec=[a for a in acts if not a.get("done") and int(a.get("energy",1))<=energy and int(a.get("social",0))<=social+1]
    rec.sort(key=lambda a:(abs(int(a.get("social",0))-social),int(a.get("minutes",0))))
    return {"agent":"ara1186","activities":len(acts),"done":len(done),
      "minutes_done":sum(int(a.get("minutes",0)) for a in done),"by_setting":by,
      "recommended":[a["name"] for a in rec[:3]],
      "note":"One marked step at a time; resting at a trail marker is allowed.",
      "disclaimer":"Not therapy or diagnosis; does not replace a qualified professional or support service."}
def demo(): return analyze(DEMO)
