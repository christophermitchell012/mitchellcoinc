#!/usr/bin/env python3
"""Build and verify Map 95's deterministic ACS foreign-born county snapshot."""
from __future__ import annotations
import argparse,csv,gzip,json,re
from pathlib import Path
from map87_build_snapshot import canonical_bytes,sha256

SCHEMA="map95-acs-foreign-born-population-v1"
COUNTY_ID=re.compile(r"^0500000US(\d{5})$")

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
        p=feature.get("properties",{}); geoid=p.get("id"); total=p.get("population_total"); foreign=p.get("foreign_born_count"); naturalized=p.get("naturalized_count"); noncitizen=p.get("not_citizen_count")
        if not isinstance(geoid,str) or len(geoid)!=5 or geoid in seen: raise SystemExit(f"invalid or duplicate GEOID: {geoid}")
        seen.add(geoid)
        for label,value in (("total",total),("foreign",foreign),("naturalized",naturalized),("noncitizen",noncitizen)):
            if value is not None and (not isinstance(value,int) or value<0): raise SystemExit(f"invalid {label} count: {geoid}")
        if foreign is not None and total is not None and foreign>total: raise SystemExit(f"foreign-born count exceeds total: {geoid}")
        if None not in (foreign,naturalized,noncitizen) and naturalized+noncitizen!=foreign: raise SystemExit(f"citizenship categories do not sum: {geoid}")
        expected_share=round(foreign*100/total,1) if total and foreign is not None else None
        expected_nat=round(naturalized*100/foreign,1) if foreign and naturalized is not None else None
        expected_non=round(noncitizen*100/foreign,1) if foreign and noncitizen is not None else None
        if (p.get("foreign_born_share"),p.get("naturalized_share"),p.get("not_citizen_share"))!=(expected_share,expected_nat,expected_non): raise SystemExit(f"derived metric mismatch: {geoid}")
        if feature.get("geometry",{}).get("type") not in {"Polygon","MultiPolygon"}: raise SystemExit(f"invalid geometry: {geoid}")
    print(json.dumps({"verified":str(path),"bytes":len(compressed),"sha256":sha256(path),"counties":len(features)},indent=2))

def main()->None:
    parser=argparse.ArgumentParser(); parser.add_argument("--verify-only",action="store_true"); parser.add_argument("output",type=Path); parser.add_argument("table",type=Path,nargs="?"); parser.add_argument("geometry_snapshot",type=Path,nargs="?"); args=parser.parse_args()
    if args.verify_only: verify_snapshot(args.output); return
    if None in (args.table,args.geometry_snapshot): parser.error("table and geometry_snapshot are required")
    rows=read_table(args.table); geometries=read_geometry_snapshot(args.geometry_snapshot); features=[]
    for geoid in sorted(geometries):
        source=geometries[geoid]; old=source["properties"]; row=rows.get(geoid,{})
        total=number(row,"B05002_E001"); foreign=number(row,"B05002_E013"); naturalized=number(row,"B05002_E014"); noncitizen=number(row,"B05002_E021")
        props={"id":geoid,"name":old["name"],"state":old["state"],"abbr":old["abbr"],"population_total":total,"foreign_born_count":foreign,"foreign_born_share":round(foreign*100/total,1) if total and foreign is not None else None,"naturalized_count":naturalized,"naturalized_share":round(naturalized*100/foreign,1) if foreign and naturalized is not None else None,"not_citizen_count":noncitizen,"not_citizen_share":round(noncitizen*100/foreign,1) if foreign and noncitizen is not None else None}
        features.append({"type":"Feature","properties":props,"geometry":source["geometry"]})
    document={"schema":SCHEMA,"source_year":2024,"source_vintage":"2020–2024 ACS 5-year","universe":"total population","county_count":len(features),"counties":{"type":"FeatureCollection","features":features}}
    args.output.write_bytes(gzip.compress(canonical_bytes(document),compresslevel=9,mtime=0)); verify_snapshot(args.output)

if __name__=="__main__": main()
