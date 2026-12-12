# Created and owned by Shoukhin.
import json,re,math
from pathlib import Path
def ident(x):
    if not isinstance(x,str) or not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9_.-]{0,63}",x):raise ValueError("invalid identifier")
    return x
def num(x,lo=0,hi=10**12):
    if type(x) is not int or not lo<=x<=hi:raise ValueError("invalid integer")
    return x
def text(x,limit=2000):
    if not isinstance(x,str) or not x.strip() or len(x)>limit or "\x00" in x:raise ValueError("invalid text")
    return x
def rows(x,limit=1000):
    if not isinstance(x,list) or len(x)>limit:raise ValueError("invalid list")
    return x
import os
def run(d):
    t=text(d["title"],100);desc=text(d["description"],5000);tags=[text(x,100) for x in rows(d["tags"],30)]
    if len(t.encode("utf-8"))>400 or len(desc.encode("utf-8"))>5000 or "<" in t or ">" in t or "<" in desc or ">" in desc or sum(len(x)+2 for x in tags)>500:raise ValueError("metadata limit")
    category=d["category_id"];kids=d["made_for_kids"]
    if not isinstance(category,str) or not re.fullmatch(r"[0-9]{1,3}",category) or type(kids) is not bool or "privacy" in d:raise ValueError("explicit private policy")
    return {"snippet":{"title":t,"description":desc,"tags":tags,"categoryId":category},"status":{"privacyStatus":"private","selfDeclaredMadeForKids":kids}}
def upload(d,video,client,media_factory):
    body=run(d);p=Path(video).resolve(strict=True)
    if not p.is_file() or p.suffix.lower()!=".mp4" or not 1<=p.stat().st_size<=512*1024**2:raise ValueError("bounded MP4 required")
    req=client.videos().insert(part="snippet,status",body=body,media_body=media_factory(str(p),mimetype="video/mp4",resumable=True),notifySubscribers=False)
    # Do not automatically retry an ambiguous upload.
    result=req.execute(num_retries=0)
    i=result.get("id") if isinstance(result,dict) else None
    if not isinstance(i,str) or not re.fullmatch(r"[A-Za-z0-9_-]{1,64}",i):raise ValueError("upload result unverified")
    return {"video_id":i,"requested_privacy":"private","submitted":True}
def live(d,video):
    token=os.environ.get("YOUTUBE_ACCESS_TOKEN")
    if not token or len(token)>4096:raise ValueError("OAuth access token required")
    from google.oauth2.credentials import Credentials
    from googleapiclient.discovery import build
    from googleapiclient.http import MediaFileUpload
    c=build("youtube","v3",credentials=Credentials(token),cache_discovery=False)
    return upload(d,video,c,MediaFileUpload)
