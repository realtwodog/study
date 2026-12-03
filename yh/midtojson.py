"""读取 MIDI 文件并将音符数据写入 JSON。"""
import json
import os
import sys

import mido


def midi_to_json(midi_path, json_path=None):
    if json_path is None:
        json_path = os.path.splitext(midi_path)[0] + ".json"

    mid = mido.MidiFile(midi_path)

    # 收集所有 tempo 变化点,用于精确的时间换算
    tempo_events = []  # [(tick, tempo)]
    for track in mid.tracks:
        time = 0
        for msg in track:
            time += msg.time
            if msg.type == "set_tempo":
                tempo_events.append((time, msg.tempo))
    tempo_events.sort()
    if not tempo_events or tempo_events[0][0] > 0:
        tempo_events.insert(0, (0, 500000))  # 默认 120 BPM
    initial_tempo = tempo_events[0][1]

    def tick_to_sec(tick):
        """根据 tempo 变化序列,把绝对 tick 时间换算为秒(支持中途变速)。"""
        sec = 0.0
        prev_tick, prev_tempo = 0, initial_tempo
        for change_tick, tempo in tempo_events:
            if change_tick >= tick:
                break
            end = min(tick, change_tick)
            sec += (end - prev_tick) * prev_tempo / mid.ticks_per_beat / 1e6
            prev_tick, prev_tempo = change_tick, tempo
        sec += (tick - prev_tick) * prev_tempo / mid.ticks_per_beat / 1e6
        return sec

    tracks = []

    for i, track in enumerate(mid.tracks):
        notes = []
        time = 0
        for msg in track:
            time += msg.time
            if msg.type == "note_on" and msg.velocity > 0:
                notes.append({
                    "note": msg.note,
                    "velocity": msg.velocity,
                    "start_tick": time,
                    "start_sec": round(tick_to_sec(time), 4),
                })
            elif msg.type == "note_off" or (msg.type == "note_on" and msg.velocity == 0):
                for n in reversed(notes):
                    if n["note"] == msg.note and "duration_tick" not in n:
                        n["end_tick"] = time
                        n["duration_tick"] = time - n["start_tick"]
                        n["end_sec"] = round(tick_to_sec(time), 4)
                        break

        tracks.append({
            "index": i,
            "name": track.name if track.name else f"Track {i}",
            "note_count": len(notes),
            "notes": notes,
        })

    data = {
        "file": os.path.basename(midi_path),
        "ticks_per_beat": mid.ticks_per_beat,
        "bpm": round(60_000_000 / initial_tempo, 2),
        "tempo_events": [
            {"tick": t, "sec": round(tick_to_sec(t), 4), "bpm": round(60_000_000 / tp, 2)}
            for t, tp in tempo_events
        ],
        "duration_seconds": round(mid.length, 3),
        "track_count": len(mid.tracks),
        "tracks": tracks,
    }

    with open(json_path, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)

    total = sum(t["note_count"] for t in tracks)
    print(f"已写入 {json_path} (共 {len(mid.tracks)} 个轨道, {total} 个音符)")
    return data


if __name__ == "__main__":
    if len(sys.argv) >= 2:
        midi_path = sys.argv[1]
        json_path = sys.argv[2] if len(sys.argv) >= 3 else None
    else:
        midi_path = input("请输入 MIDI 文件路径: ").strip('" ')
        json_path = None
    midi_to_json(midi_path, json_path)
