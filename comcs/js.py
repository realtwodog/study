import rtmidi,keyboard


def midi_callback(message, delta_time):
    """MIDI消息回调函数"""
    midi_message, delta_time = message
    # 解析MIDI消息
    if len(midi_message) >= 3:
        status = midi_message[0]
        data1 = midi_message[1]
        data2 = midi_message[2]
        
        # 判断消息类型
        msg_type = status & 0xF0  # 获取状态字节的高4位
        
        if msg_type == 0x90:  # 音符开 (Note On)
            print(f"MIDI Note On: 通道 {(status & 0x0F) + 1}, 音符 {data1}, 力度 {data2}")
        elif msg_type == 0x80:  # 音符关 (Note Off)
            print(f"MIDI Note Off: 通道 {(status & 0x0F) + 1}, 音符 {data1}, 力度 {data2}")
        elif msg_type == 0xB0:  # 控制器变化 (Control Change)
            print(f"MIDI Control Change: 通道 {(status & 0x0F) + 1}, 控制器 {data1}, 值 {data2}")
        elif msg_type == 0xC0:  # 程序变化 (Program Change)
            print(f"MIDI Program Change: 通道 {(status & 0x0F) + 1}, 程序号 {data1}")
        elif msg_type == 0xE0:  # 音调轮变化 (Pitch Wheel)
            pitch_value = (data2 << 7) | data1
            print(f"MIDI Pitch Wheel: 通道 {(status & 0x0F) + 1}, 值 {pitch_value}")
        else:
            print(f"MIDI 消息: 状态 {hex(status)}, 数据 [{data1}, {data2}]")
    elif len(midi_message) == 2:  # 可能是程序变化或通道压力
        status = midi_message[0]
        data1 = midi_message[1]
        msg_type = status & 0xF0
        if msg_type == 0xC0:
            print(f"MIDI Program Change: 通道 {(status & 0x0F) + 1}, 程序号 {data1}")
        elif msg_type == 0xD0:
            print(f"MIDI Channel Pressure: 通道 {(status & 0x0F) + 1}, 压力值 {data1}")
    else:
        print(f"未知MIDI消息: {midi_message}")

# 创建MIDI输入实例
midi_in = rtmidi.MidiIn()

# 获取可用的MIDI输入端口
available_ports = midi_in.get_ports()
print(f"当前系统检测到的所有 MIDI 输入端口: {available_ports}")

if available_ports:
    # 打开第一个可用的MIDI端口
    port_index = 0  # 您可以根据需要选择不同的端口
    midi_in.open_port(port_index)
    print(f"已打开 MIDI 输入端口: {available_ports[port_index]}")
    
    # 设置回调函数以处理传入的MIDI消息
    midi_in.set_callback(midi_callback)

    keyboard.wait('esc')
else:
    print("未找到可用的MIDI输入端口")