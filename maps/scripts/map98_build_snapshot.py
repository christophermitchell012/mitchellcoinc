#!/usr/bin/env python3
"""Build and verify Map 98's deterministic ACS household-type snapshot."""
from __future__ import annotations
import argparse,csv,gzip,json,re
from pathlib import Path
from map87_build_snapshot import canonical_bytes,sha256

SCHEMA="map98-acs-household-type-v1"
COUNTY_ID=re.compile(r"^0500000US(\d{5})$")
FIELDS={
    "family": "B11001_E002",
    "married_couple": "B11001_E003",
    "other_family": "B11001_E004",
    "male_no_spouse": "B11001_E005",
    "female_no_spouse": "B11001_E006",
    "nonfamily": "B11001_E007",
    "living_alone": "B11001_E008",
    "nonfamily_not_alone": "B11001_E009",
}

def number(row:dict[str,str],field:str)->int|None:
    try: result=int(row[field])
    except (KeyError,TypeError,ValueError): return None
    return result if result>=0 else None

def read_table(path:Path)->dict[str,dict[str,str]]:
    rows={}
    with path.open(encoding="utf-8",newline="") as handle:
        for row in csv.DictReader(handle,delimiter="|"):
            match=COUNTY_ID.match(row.get("GEO_ID",""))
            if match: rows[match.group(1)]=row
    return rows

def read_geometry_snapshot(path:Path)->dict[str,dict]:
    document=json.loads(gzip.decompress(path.read_bytes()))
    return {feature["properties"]["id"]:feature for feature in document.get("counties",{}).get("features",[])}

def verify_snapshot(path:Path)->None:
    compressed=path.read_bytes(); raw=gzip.decompress(compressed); document=json.loads(raw)
    if raw!=canonical_bytes(document) or compressed!=gzip.compress(raw,compresslevel=9,mtime=0): raise SystemExit("snapshot is not canonical deterministic gzip")
    if document.get("schema")!=SCHEMA or document.get("source_year")!=2024: raise SystemExit("unexpected schema or source year")
    features=document.get("counties",{}).get("features",[])
    if len(features)!=document.get("county_count") or len(features)!=3222: raise SystemExit("unexpected county count")
    seen=set()
    for feature in features:
        p=feature.get("properties",{}); geoid=p.get("id"); total=p.get("households_total")
        if not isinstance(geoid,str) or len(geoid)!=5 or geoid in seen: raise SystemExit(f"invalid or duplicate GEOID: {geoid}")
        seen.add(geoid)
        if total is not None and (not isinstance(total,int) or total<0): raise SystemExit(f"invalid total: {geoid}")
        for group in FIELDS:
            count=p.get(group+"_count"); share=p.get(group+"_share")
            if count is not None and (not isinstance(count,int) or count<0 or total is not None and count>total): raise SystemExit(f"invalid {group} count: {geoid}")
            expected=round(count*100/total,1) if total and count is not None else None
            if share!=expected: raise SystemExit(f"derived {group} share mismatch: {geoid}")
        values={group:p.get(group+"_count") for group in FIELDS}
        if total is not None and all(v is not None for v in values.values()):
            checks=[
                values["family"]+values["nonfamily"]==total,
                values["married_couple"]+values["other_family"]==values["family"],
                values["male_no_spouse"]+values["female_no_spouse"]==values["other_family"],
                values["living_alone"]+values["nonfamily_not_alone"]==values["nonfamily"],
            ]
            if not all(checks): raise SystemExit(f"category sum mismatch: {geoid}")
        if feature.get("geometry",{}).get("type") not in {"Polygon","MultiPolygon"}: raise SystemExit(f"invalid geometry: {geoid}")
    print(json.dumps({"verified":str(path),"bytes":len(compressed),"sha256":sha256(path),"counties":len(features)},indent=2))

def main()->None:
    parser=argparse.ArgumentParser(); parser.add_argument("--verify-only",action="store_true"); parser.add_argument("output",type=Path); parser.add_argument("table",type=Path,nargs="?"); parser.add_argument("geometry_snapshot",type=Path,nargs="?"); args=parser.parse_args()
    if args.verify_only: verify_snapshot(args.output); return
    if None in (args.table,args.geometry_snapshot): parser.error("table and geometry_snapshot are required")
    rows=read_table(args.table); geometries=read_geometry_snapshot(args.geometry_snapshot); features=[]
    for geoid in sorted(geometries):
        source=geometries[geoid]; old=source["properties"]; row=rows.get(geoid,{})
        total=number(row,"B11001_E001"); props={"id":geoid,"name":old["name"],"state":old["state"],"abbr":old["abbr"],"households_total":total}
        for group,field in FIELDS.items():
            count=number(row,field); props[group+"_count"]=count; props[group+"_share"]=round(count*100/total,1) if total and count is not None else None
        features.append({"type":"Feature","properties":props,"geometry":source["geometry"]})
    document={"schema":SCHEMA,"source_year":2024,"source_vintage":"2020–2024 ACS 5-year","universe":"households","county_count":len(features),"counties":{"type":"FeatureCollection","features":features}}
    args.output.write_bytes(gzip.compress(canonical_bytes(document),compresslevel=9,mtime=0)); verify_snapshot(args.output)

if __name__=="__main__": main()
