import rtmidi
import keyboard


# 1. 创建 MidiOut 对象
midi_out = rtmidi.MidiOut()

# 2. 获取所有可用端口
available_ports = midi_out.get_ports()

print(f"当前系统检测到的所有 MIDI 端口: {available_ports}")

# 3. 自动寻找 loopMIDI 端口
i = int(input("请输入 loopMIDI 端口的索引: "))
midi_out.open_port(i)


    
button_mapping = [0,0,0,0]
nf = 100
def on_action(event):
    global nf
    if event.name == 'a':
        if event.event_type == 'up' and button_mapping[0] == 1:
            # 发送 MIDI Note Off 消息 (C4, velocity 0)
            midi_out.send_message([0x80, 108, 0])  # 0x80 = Note Off, 60 = C4, 0 = velocity
            print("发送 MIDI Note Off: C4")
            button_mapping[0] = 0
        elif event.event_type == 'down' and button_mapping[0] == 0:
            # 发送 MIDI Note On 消息 (C4, velocity 100)
            midi_out.send_message([0x90, 108, nf])  # 0x90 = Note On, 60 = C4, 100 = velocity
            print(f"发送 MIDI Note On: C4 (velocity {nf})")
            button_mapping[0] = 1
        
    elif event.name == 's':
        if event.event_type == 'up' and button_mapping[1] == 1:
            midi_out.send_message([0x80, 62, 0])  # D4 Note Off
            print("发送 MIDI Note Off: D4")
            button_mapping[1] = 0
        elif event.event_type == 'down' and button_mapping[1] == 0:
            midi_out.send_message([0x90, 62, nf])  # D4 Note On
            print(f"发送 MIDI Note On: D4 (velocity {nf})")
            button_mapping[1] = 1
    elif event.name == 'up':
        if event.event_type == 'up' and button_mapping[2] == 1:
            print("up")
            button_mapping[2] = 0
            nf = nf + 10
            if nf > 100:
                nf = 100

        elif event.event_type == 'down' and button_mapping[2] == 0:
            button_mapping[2] = 1
    elif event.name == 'down':
        if event.event_type == 'down' and button_mapping[3] == 0:
            print("down")
            button_mapping[3] = 1
            nf = nf - 10
            if nf < 10:
                nf = 10
        elif event.event_type == 'up' and button_mapping[3] == 1:
            button_mapping[3] = 0
        


keyboard.hook(on_action)
keyboard.wait('esc') 

