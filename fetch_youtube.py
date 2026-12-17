#!/usr/bin/env python3
"""Fetch YouTube RSS -> sources/youtube_index.json. Stdlib only, no key."""
import json, pathlib, urllib.request, xml.etree.ElementTree as ET
CFG=json.loads(pathlib.Path("sources/eyes.json").read_text())
CID=CFG["youtube"]["channel_id"]
NS={"a":"http://www.w3.org/2005/Atom","yt":"http://www.youtube.com/xml/schemas/2015","media":"http://search.yahoo.com/mrss/"}
def parse(data):
    feed=ET.fromstring(data); items=[]
    for e in feed.findall("a:entry",NS):
        vid=e.findtext("yt:videoId",default="",namespaces=NS)
        items.append({"source":"youtube","eye":"youtube-upload-eye","id":vid,
          "title":e.findtext("a:title",default="",namespaces=NS),
          "description":e.findtext("media:group/media:description",default="",namespaces=NS),
          "tags":[],"collection":"",
          "url":f"https://www.youtube.com/watch?v={vid}",
          "thumbnail":f"https://i.ytimg.com/vi/{vid}/hqdefault.jpg",
          "published":e.findtext("a:published",default="",namespaces=NS)[:10],
          "owner":"@Taylor-b7h3g"})
    return items
def main():
    url=f"https://www.youtube.com/feeds/videos.xml?channel_id={CID}"
    req=urllib.request.Request(url,headers={"User-Agent":"eyes-indexer/1.0"})
    data=urllib.request.urlopen(req,timeout=30).read()
    items=parse(data)
    pathlib.Path("sources/youtube_index.json").write_text(json.dumps({"items":items},indent=2))
    print(f"{len(items)} videos -> sources/youtube_index.json")
if __name__=="__main__": main()
