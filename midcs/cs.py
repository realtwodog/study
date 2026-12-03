import mido
# 读取MIDI文件
midi_file = mido.MidiFile('./summer.mid')
# 打印基本信息
print(f"文件类型: {midi_file.type}")
print(f"轨道数量: {len(midi_file.tracks)}")
print(f"总时长: {midi_file.length} 秒")
# 遍历轨道与消息
str = midi_file.tracks[0][123].time
print(str)
