#!/usr/bin/env python3
"""
TCX to FIT converter.

Converts a Garmin TCX (TrainingCenterDatabase) activity file into a FIT file
using the official Garmin FIT SDK for Python.

Install dependency first:
    pip install garmin-fit-sdk

Usage:
    python tcx_to_fit.py activity.tcx
    python tcx_to_fit.py activity.tcx -o output.fit
"""

import argparse
import os
import sys
import xml.etree.ElementTree as ET
from datetime import datetime, timezone

try:
    from garmin_fit_sdk import Encoder
except ImportError:
    sys.exit(
        "Missing dependency 'garmin-fit-sdk'.\n"
        "Install it with:  pip install garmin-fit-sdk"
    )

# TCX XML namespaces
NS = {
    "tcx": "http://www.garmin.com/xmlschemas/TrainingCenterDatabase/v2",
    "ext": "http://www.garmin.com/xmlschemas/ActivityExtension/v2",
}

# FIT message numbers (from the FIT Profile)
MESG_FILE_ID = 0
MESG_FILE_CREATOR = 49
MESG_DEVICE_INFO = 23
MESG_EVENT = 21
MESG_RECORD = 20
MESG_LAP = 19
MESG_SESSION = 18
MESG_ACTIVITY = 34

# FIT enum values
FILE_ACTIVITY = 4
MANUFACTURER_GARMIN = 1
EVENT_TIMER = 0
EVENT_LAP = 9
EVENT_TYPE_START = 0
EVENT_TYPE_STOP = 1
EVENT_TYPE_STOP_ALL = 4
INTENSITY_ACTIVE = 0
LAP_TRIGGER_MANUAL = 0
ACTIVITY_TYPE_MANUAL = 0

SPORT_MAP = {
    "Running": 1,
    "Biking": 2,
    "Cycling": 2,
    "Walking": 11,
    "Hiking": 17,
    "Swimming": 5,
    "Other": 0,
    "Generic": 0,
}

# FIT sub_sport enum values
SUB_SPORT_MAP = {
    "Running": 2,       # street (outdoor run)
    "Biking": 7,        # road
    "Cycling": 7,       # road
    "Walking": 2,       # street
    "Hiking": 3,        # trail
    "Swimming": 17,     # lap_swimming
    "Other": 0,         # generic
    "Generic": 0,       # generic
}

SEMICIRCLE = 2**31 / 180.0  # degrees -> semicircles


def _text(elem, tag, ns="tcx"):
    if elem is None:
        return None
    child = elem.find(f"{ns}:{tag}", NS)
    if child is None or child.text is None:
        return None
    return child.text.strip()


def _float(elem, tag, ns="tcx"):
    v = _text(elem, tag, ns)
    return float(v) if v is not None else None


def _int(elem, tag, ns="tcx"):
    v = _text(elem, tag, ns)
    return int(float(v)) if v is not None else None


def parse_time(text):
    if text is None:
        return None
    text = text.replace("Z", "+00:00")
    dt = datetime.fromisoformat(text)
    if dt.tzinfo is None:
        dt = dt.replace(tzinfo=timezone.utc)
    return dt


def parse_tcx(path):
    """Parse a TCX file into a dict describing the activity."""
    tree = ET.parse(path)
    root = tree.getroot()

    activity = root.find(".//tcx:Activity", NS)
    if activity is None:
        sys.exit("No <Activity> element found — not a valid TCX activity file.")

    sport = activity.get("Sport", "Generic")
    activity_id = parse_time(_text(activity, "Id"))

    laps = []
    for lap in activity.findall("tcx:Lap", NS):
        lap_start = parse_time(lap.get("StartTime"))
        total_time = _float(lap, "TotalTimeSeconds")
        distance = _float(lap, "DistanceMeters")
        max_speed = _float(lap, "MaximumSpeed")
        calories = _int(lap, "Calories")
        avg_hr = _int(lap.find("tcx:AverageHeartRateBpm", NS), "Value") if lap.find("tcx:AverageHeartRateBpm", NS) is not None else None
        max_hr = _int(lap.find("tcx:MaximumHeartRateBpm", NS), "Value") if lap.find("tcx:MaximumHeartRateBpm", NS) is not None else None

        lx = lap.find(".//ext:LX", NS)
        avg_speed = _float(lx, "AvgSpeed", "ext") if lx is not None else None
        avg_cad = _int(lx, "AvgRunCadence", "ext") if lx is not None else None
        max_cad = _int(lx, "MaxRunCadence", "ext") if lx is not None else None
        avg_watts = _int(lx, "AvgWatts", "ext") if lx is not None else None
        max_watts = _int(lx, "MaxWatts", "ext") if lx is not None else None

        records = []
        for tp in lap.findall(".//tcx:Trackpoint", NS):
            time = parse_time(_text(tp, "Time"))
            pos = tp.find("tcx:Position", NS)
            lat = _float(pos, "LatitudeDegrees") if pos is not None else None
            lon = _float(pos, "LongitudeDegrees") if pos is not None else None
            alt = _float(tp, "AltitudeMeters")
            dist = _float(tp, "DistanceMeters")
            hr_elem = tp.find("tcx:HeartRateBpm", NS)
            hr = _int(hr_elem, "Value") if hr_elem is not None else None

            tpx = tp.find(".//ext:TPX", NS)
            speed = _float(tpx, "Speed", "ext") if tpx is not None else None
            cadence = _int(tpx, "RunCadence", "ext") if tpx is not None else None
            watts = _int(tpx, "Watts", "ext") if tpx is not None else None

            records.append({
                "timestamp": time,
                "lat": lat,
                "lon": lon,
                "alt": alt,
                "distance": dist,
                "heart_rate": hr,
                "speed": speed,
                "cadence": cadence,
                "watts": watts,
            })

        laps.append({
            "start": lap_start,
            "total_time": total_time,
            "distance": distance,
            "max_speed": max_speed,
            "calories": calories,
            "avg_hr": avg_hr,
            "max_hr": max_hr,
            "avg_speed": avg_speed,
            "avg_cadence": avg_cad,
            "max_cadence": max_cad,
            "avg_watts": avg_watts,
            "max_watts": max_watts,
            "records": records,
        })

    creator_elem = activity.find("tcx:Creator", NS)
    creator = None
    if creator_elem is not None:
        ver_elem = creator_elem.find("tcx:Version", NS)
        creator = {
            "name": _text(creator_elem, "Name"),
            "unit_id": _int(creator_elem, "UnitId"),
            "product_id": _int(creator_elem, "ProductID"),
            "version_major": _int(ver_elem, "VersionMajor") if ver_elem is not None else None,
            "version_minor": _int(ver_elem, "VersionMinor") if ver_elem is not None else None,
        }

    return {
        "sport": sport,
        "id": activity_id,
        "laps": laps,
        "creator": creator,
    }


def _calc_cadence_stats(records):
    """Calculate avg cadence, max cadence, and total cycles from records."""
    cadences = [r["cadence"] for r in records if r["cadence"] is not None]
    if not cadences:
        return None, None, 0
    avg_cad = int(round(sum(cadences) / len(cadences)))
    max_cad = max(cadences)
    total_cycles = 0
    for j, r in enumerate(records):
        if r["cadence"] is not None and j > 0 and records[j - 1]["timestamp"] is not None:
            dt = (r["timestamp"] - records[j - 1]["timestamp"]).total_seconds()
            total_cycles += r["cadence"] * dt / 60.0
    return avg_cad, max_cad, int(round(total_cycles))


def build_fit(data, out_path):
    """Write a FIT file from parsed activity data."""
    encoder = Encoder()

    sport_enum = SPORT_MAP.get(data["sport"], 0)
    creator = data["creator"] or {}
    product = creator.get("product_id") or 0
    serial = creator.get("unit_id") or 0
    start_time = data["laps"][0]["start"] if data["laps"] else data["id"]
    if start_time is None:
        start_time = datetime.now(timezone.utc)

    # --- File Id ---
    encoder.write_mesg({
        "mesg_num": MESG_FILE_ID,
        "type": FILE_ACTIVITY,
        "manufacturer": MANUFACTURER_GARMIN,
        "product": product,
        "serial_number": serial if serial else None,
        "time_created": data["id"] or start_time,
    })

    # --- File Creator ---
    encoder.write_mesg({
        "mesg_num": MESG_FILE_CREATOR,
        "hardware_version": 0,
    })

    # --- Device Info ---
    if data["creator"]:
        v_major = creator.get("version_major") or 0
        v_minor = creator.get("version_minor") or 0
        sw_version = (v_major * 100 + v_minor) / 100.0
        encoder.write_mesg({
            "mesg_num": MESG_DEVICE_INFO,
            "timestamp": start_time,
            "device_index": 0,
            "manufacturer": MANUFACTURER_GARMIN,
            "product": product,
            "serial_number": serial if serial else None,
            "software_version": sw_version,
            "device_name": (creator.get("name") or "Garmin")[:20],
        })

    # --- Start event ---
    encoder.write_mesg({
        "mesg_num": MESG_EVENT,
        "timestamp": start_time,
        "event": EVENT_TIMER,
        "event_type": EVENT_TYPE_START,
    })

    # --- Records + Laps (interleaved per FIT spec) ---
    total_records = 0
    grand_total_cycles = 0

    for i, lap in enumerate(data["laps"]):
        for r in lap["records"]:
            rec = {"mesg_num": MESG_RECORD, "timestamp": r["timestamp"]}
            if r["lat"] is not None and r["lon"] is not None:
                rec["position_lat"] = int(round(r["lat"] * SEMICIRCLE))
                rec["position_long"] = int(round(r["lon"] * SEMICIRCLE))
            if r["alt"] is not None:
                rec["altitude"] = r["alt"]
            if r["distance"] is not None:
                rec["distance"] = r["distance"]
            if r["heart_rate"] is not None:
                rec["heart_rate"] = r["heart_rate"]
            if r["speed"] is not None:
                rec["speed"] = r["speed"]
            if r["cadence"] is not None:
                rec["cadence"] = r["cadence"]
            if r["watts"] is not None:
                rec["power"] = r["watts"]
            encoder.write_mesg(rec)
            total_records += 1

        # Derive cadence stats from records when LX summary is missing
        rec_avg_cad, rec_max_cad, lap_total_cycles = _calc_cadence_stats(lap["records"])
        grand_total_cycles += lap_total_cycles

        lap_avg_cad = lap["avg_cadence"] if lap["avg_cadence"] is not None else rec_avg_cad
        lap_max_cad = lap["max_cadence"] if lap["max_cadence"] is not None else rec_max_cad

        lap_end = lap["records"][-1]["timestamp"] if lap["records"] else lap["start"]
        lap_mesg = {
            "mesg_num": MESG_LAP,
            "message_index": i,
            "timestamp": lap_end,
            "event": EVENT_LAP,
            "event_type": EVENT_TYPE_STOP,
            "start_time": lap["start"],
            "total_elapsed_time": lap["total_time"] or 0.0,
            "total_timer_time": lap["total_time"] or 0.0,
            "total_distance": lap["distance"] or 0.0,
            "total_calories": lap["calories"] or 0,
            "avg_speed": lap["avg_speed"] or 0.0,
            "max_speed": lap["max_speed"] or 0.0,
            "avg_heart_rate": lap["avg_hr"] or 0,
            "max_heart_rate": lap["max_hr"] or 0,
            "avg_cadence": lap_avg_cad or 0,
            "max_cadence": lap_max_cad or 0,
            "avg_power": lap["avg_watts"] or 0,
            "max_power": lap["max_watts"] or 0,
            "intensity": INTENSITY_ACTIVE,
            "lap_trigger": LAP_TRIGGER_MANUAL,
            "sport": sport_enum,
        }
        if lap_total_cycles > 0:
            lap_mesg["total_cycles"] = lap_total_cycles
        encoder.write_mesg(lap_mesg)

    # --- Session ---
    all_records = [r for lap in data["laps"] for r in lap["records"]]
    total_time = sum((l["total_time"] or 0) for l in data["laps"])
    total_dist = sum((l["distance"] or 0) for l in data["laps"])
    total_cal = sum((l["calories"] or 0) for l in data["laps"])
    avg_hr = max((l["avg_hr"] or 0) for l in data["laps"]) if data["laps"] else 0
    max_hr = max((l["max_hr"] or 0) for l in data["laps"]) if data["laps"] else 0
    avg_speed = (total_dist / total_time) if total_time else 0.0
    max_speed = max((l["max_speed"] or 0) for l in data["laps"]) if data["laps"] else 0.0

    all_cadences = [r["cadence"] for r in all_records if r["cadence"] is not None]
    if all_cadences:
        avg_cad = int(round(sum(all_cadences) / len(all_cadences)))
        max_cad = max(all_cadences)
    else:
        lap_avg_cads = [l["avg_cadence"] for l in data["laps"] if l["avg_cadence"] is not None]
        lap_max_cads = [l["max_cadence"] for l in data["laps"] if l["max_cadence"] is not None]
        avg_cad = int(round(sum(lap_avg_cads) / len(lap_avg_cads))) if lap_avg_cads else 0
        max_cad = max(lap_max_cads) if lap_max_cads else 0

    avg_watts = max((l["avg_watts"] or 0) for l in data["laps"]) if data["laps"] else 0
    max_watts = max((l["max_watts"] or 0) for l in data["laps"]) if data["laps"] else 0

    sub_sport_enum = SUB_SPORT_MAP.get(data["sport"], 0)
    session_end = all_records[-1]["timestamp"] if all_records else start_time
    session_mesg = {
        "mesg_num": MESG_SESSION,
        "timestamp": session_end,
        "start_time": start_time,
        "sport": sport_enum,
        "sub_sport": sub_sport_enum,
        "total_elapsed_time": total_time,
        "total_timer_time": total_time,
        "total_distance": total_dist,
        "total_calories": total_cal,
        "avg_speed": avg_speed,
        "max_speed": max_speed,
        "avg_heart_rate": avg_hr,
        "max_heart_rate": max_hr,
        "avg_cadence": avg_cad,
        "max_cadence": max_cad,
        "avg_power": avg_watts,
        "max_power": max_watts,
        "first_lap_index": 0,
        "num_laps": len(data["laps"]),
    }
    if grand_total_cycles > 0:
        session_mesg["total_cycles"] = grand_total_cycles
    encoder.write_mesg(session_mesg)

    # --- Activity ---
    encoder.write_mesg({
        "mesg_num": MESG_ACTIVITY,
        "timestamp": session_end,
        "total_timer_time": total_time,
        "num_sessions": 1,
        "type": ACTIVITY_TYPE_MANUAL,
        "event": EVENT_LAP,
        "event_type": EVENT_TYPE_STOP_ALL,
    })

    # --- Stop all event ---
    encoder.write_mesg({
        "mesg_num": MESG_EVENT,
        "timestamp": session_end,
        "event": EVENT_TIMER,
        "event_type": EVENT_TYPE_STOP_ALL,
    })

    fit_bytes = encoder.close()

    with open(out_path, "wb") as f:
        f.write(fit_bytes)

    return total_records


def tcx_to_fit(in_path, out_path):
    print(f"Parsing TCX: {in_path}")
    data = parse_tcx(in_path)

    n_records = sum(len(l["records"]) for l in data["laps"])
    print(f"  Sport: {data['sport']}")
    print(f"  Laps: {len(data['laps'])}")
    print(f"  Trackpoints: {n_records}")
    if data["creator"]:
        print(f"  Device: {data['creator'].get('name')} (product {data['creator'].get('product_id')})")

    print(f"Writing FIT: {out_path}")
    written = build_fit(data, out_path)
    size = os.path.getsize(out_path)
    print(f"Done. {written} records written, {size} bytes.")


if __name__ == "__main__":
    tcx_to_fit("2.tcx", "2.fit")
