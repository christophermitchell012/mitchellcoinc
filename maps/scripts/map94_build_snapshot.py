#!/usr/bin/env python3
"""Build and verify Map 94's deterministic ACS older-adult county snapshot."""
from __future__ import annotations
import argparse,csv,gzip,json,re
from pathlib import Path
from map87_build_snapshot import canonical_bytes,sha256

SCHEMA="map94-acs-older-adult-population-v1"
COUNTY_ID=re.compile(r"^0500000US(\d{5})$")
AGE_65_PLUS=("B01001_E020","B01001_E021","B01001_E022","B01001_E023","B01001_E024","B01001_E025","B01001_E044","B01001_E045","B01001_E046","B01001_E047","B01001_E048","B01001_E049")
AGE_85_PLUS=("B01001_E025","B01001_E049")

def number(row:dict[str,str],field:str)->int|None:
    try: result=int(row[field])
    except (KeyError,TypeError,ValueError): return None
    return result if result>=0 else None

def total_fields(row:dict[str,str],fields:tuple[str,...])->int|None:
    values=[number(row,field) for field in fields]
    return sum(values) if all(value is not None for value in values) else None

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
        p=feature.get("properties",{}); geoid=p.get("id"); population=p.get("population_total"); older=p.get("older_adult_count"); older_share=p.get("older_adult_share"); oldest=p.get("age_85_plus_count"); oldest_share=p.get("age_85_plus_share")
        if not isinstance(geoid,str) or len(geoid)!=5 or geoid in seen: raise SystemExit(f"invalid or duplicate GEOID: {geoid}")
        seen.add(geoid)
        if population is not None and (not isinstance(population,int) or population<0): raise SystemExit(f"invalid population: {geoid}")
        if older is not None and (not isinstance(older,int) or older<0 or population is not None and older>population): raise SystemExit(f"invalid older-adult count: {geoid}")
        if oldest is not None and (not isinstance(oldest,int) or oldest<0 or older is not None and oldest>older): raise SystemExit(f"invalid age-85-plus count: {geoid}")
        expected_older=round(older*100/population,1) if population and older is not None else None
        expected_oldest=round(oldest*100/population,1) if population and oldest is not None else None
        if older_share!=expected_older or oldest_share!=expected_oldest: raise SystemExit(f"derived metric mismatch: {geoid}")
        if feature.get("geometry",{}).get("type") not in {"Polygon","MultiPolygon"}: raise SystemExit(f"invalid geometry: {geoid}")
    print(json.dumps({"verified":str(path),"bytes":len(compressed),"sha256":sha256(path),"counties":len(features)},indent=2))

def main()->None:
    parser=argparse.ArgumentParser(); parser.add_argument("--verify-only",action="store_true"); parser.add_argument("output",type=Path); parser.add_argument("age_table",type=Path,nargs="?"); parser.add_argument("geometry_snapshot",type=Path,nargs="?"); args=parser.parse_args()
    if args.verify_only: verify_snapshot(args.output); return
    if None in (args.age_table,args.geometry_snapshot): parser.error("age_table and geometry_snapshot are required")
    rows=read_table(args.age_table); geometries=read_geometry_snapshot(args.geometry_snapshot); features=[]
    for geoid in sorted(geometries):
        source=geometries[geoid]; old=source["properties"]; row=rows.get(geoid,{}); population=number(row,"B01001_E001"); older=total_fields(row,AGE_65_PLUS); oldest=total_fields(row,AGE_85_PLUS); older_share=round(older*100/population,1) if population and older is not None else None; oldest_share=round(oldest*100/population,1) if population and oldest is not None else None
        props={"id":geoid,"name":old["name"],"state":old["state"],"abbr":old["abbr"],"population_total":population,"older_adult_count":older,"older_adult_share":older_share,"age_85_plus_count":oldest,"age_85_plus_share":oldest_share}
        features.append({"type":"Feature","properties":props,"geometry":source["geometry"]})
    document={"schema":SCHEMA,"source_year":2024,"source_vintage":"2020–2024 ACS 5-year","universe":"total population","county_count":len(features),"counties":{"type":"FeatureCollection","features":features}}
    args.output.write_bytes(gzip.compress(canonical_bytes(document),compresslevel=9,mtime=0)); verify_snapshot(args.output)

if __name__=="__main__": main()
