import json
import keyboard,rtmidi

voice_range = 0 #升降调
voice_presss = 100 #音量
ctrl_status = False

def note_math(voicenmae):
    C4note = 60
    lisdir = {
        "C":0,
        "D":2,
        "E":4,
        "F":5,
        "G":7,
        "A":9,
        "B":11
        }
    voive_note = C4note + 12*(int(voicenmae[1])-4)
    voive_note = voive_note + lisdir[voicenmae[0]]
    if len(voicenmae) == 3:
        if voicenmae[2] == "#":
            voive_note = voive_note + 1
        elif voicenmae[2] == "b":
            voive_note = voive_note - 1
    return voive_note

with open("config.json", "r") as f:
        note_key = json.load(f)
for key,value in note_key.items():
    note_key[key] = note_math(value)

def control_note(event):
    global voice_range,voice_presss,ctrl_status
    try:
        note = note_key[event.name]
        if event.event_type == 'down' and note < 1000:
            midi_out.send_message([0x90, note + voice_range, voice_presss])  # Note On
            print(f"发送 MIDI Note On: {event.name} (note {note + voice_range}, velocity {voice_presss})")
            note = note + 1000
            note_key[event.name] = note
            return
        elif event.event_type == 'up' and note > 1000:
            note = note - 1000
            midi_out.send_message([0x80, note + voice_range, 0])  # Note Off
            print(f"发送 MIDI Note Off: {event.name} (note {note + voice_range})")
            note_key[event.name] = note
            return
    except:
        if event.name == "ctrl" and event.event_type == 'down':
            ctrl_status = True
        elif event.name == "ctrl" and event.event_type == 'up':
            ctrl_status = False
        if event.name == "right" and event.event_type == 'down':
            if ctrl_status:
                voice_range = voice_range + 1
                if voice_range+max_note > 108:
                    voice_range = 108 - max_note
            elif voice_range + max_note + 12 < 108:
                voice_range = voice_range + 12
        elif event.name == "left" and event.event_type == 'down':
            if ctrl_status:
                voice_range = voice_range - 1
                if min_note + voice_range < 21:
                    voice_range = 21 - min_note
            elif voice_range + min_note - 12 > 21:
                voice_range = voice_range - 12

        elif event.name == "up" and event.event_type == 'down':
            voice_presss = voice_presss + 10
            if voice_presss > 127:
                voice_presss = 127

        elif event.name == "down" and event.event_type == 'down':
            voice_presss = voice_presss - 10
            if voice_presss < 0:
                voice_presss = 0

        if event.event_type == 'down':
            print(f"当前升降调: {voice_range}, 当前音量: {voice_presss}")
    
        

if __name__ == "__main__":
    print("up,down:升降音量")
    print("left,right""：升降调（ctrl+left/right：微调升降调）")
    max_note = max(note_key.values())
    min_note = min(note_key.values())
    midi_out = rtmidi.MidiOut()
    print("可用的MIDI输出端口:", midi_out.get_ports())
    port_index = int(input("请输入要使用的MIDI输出端口索引: "))
    midi_out.open_port(port_index)
    print(f"已打开 MIDI 输出端口: {midi_out.get_port_name(port_index)}")

    keyboard.hook(control_note)
    keyboard.wait('esc')

