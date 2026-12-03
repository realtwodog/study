import xml.etree.ElementTree as ET
from datetime import datetime, timezone
import struct
import zlib
import fit_config

# --- FIT 协议常量定义 ---
# (这部分代码保持不变)
BASE_TYPE_ENUM = 0x00
BASE_TYPE_UINT8 = 0x02
BASE_TYPE_UINT16 = 0x03
BASE_TYPE_UINT32 = 0x04
BASE_TYPE_SINT32 = 0x08
BASE_TYPE_FLOAT32 = 0x0C

MESG_NUM_FILE_ID = 0
MESG_NUM_SESSION = 18
MESG_NUM_LAP = 19
MESG_NUM_RECORD = 20

FIELD_NUM_FILE_ID_TYPE = 0
FIELD_NUM_FILE_ID_MANUFACTURER = 1
FIELD_NUM_FILE_ID_PRODUCT = 2
FIELD_NUM_FILE_ID_SERIAL_NUMBER = 3
FIELD_NUM_FILE_ID_TIME_CREATED = 4

FIELD_NUM_SPORT = 5
FIELD_NUM_START_TIME = 2
FIELD_NUM_TOTAL_ELAPSED_TIME = 7
FIELD_NUM_TOTAL_TIMER_TIME = 8
FIELD_NUM_TOTAL_DISTANCE = 9
FIELD_NUM_MAX_SPEED = 10
FIELD_NUM_TOTAL_CALORIES = 11

FIELD_NUM_TIMESTAMP = 253
FIELD_NUM_POSITION_LAT = 0
FIELD_NUM_POSITION_LONG = 1
FIELD_NUM_CADENCE = 4

SPORT_RUNNING = 1
MANUFACTURER_GARMIN = 1

# --- 辅助函数 ---

def get_namespace(tag):
    """从XML标签中提取命名空间URI"""
    if tag[0] == '{':
        return tag[1:].split('}')[0]
    return ""

def calculate_crc(data):
    """计算 CRC-16-CCITT"""
    return zlib.crc32(data, 0) & 0xFFFF

# *** 关键修改 1: 修改函数定义和内部实现 ***
def write_definition_message(buffer, local_msg_type, global_msg_num, fields):
    """向一个bytearray buffer中写入一个定义消息"""
    header = struct.pack('<B', 0x40 | local_msg_type)
    buffer.extend(header)
    buffer.extend(struct.pack('<B', 0))    # Reserved
    buffer.extend(struct.pack('<B', 0))    # Architecture
    buffer.extend(struct.pack('<H', global_msg_num))
    buffer.extend(struct.pack('<B', len(fields)))
    
    for field_def in fields:
        field_num, size, base_type = field_def
        buffer.extend(struct.pack('<B', field_num))
        buffer.extend(struct.pack('<B', size))
        buffer.extend(struct.pack('<B', base_type))

# *** 关键修改 2: 修改函数定义和内部实现 ***
def write_data_message(buffer, local_msg_type, data):
    """向一个bytearray buffer中写入一个数据消息"""
    header = struct.pack('<B', local_msg_type)
    buffer.extend(header)
    for value in data:
        buffer.extend(value)

def datetime_to_fit_timestamp(dt):
    """将 datetime 对象转换为 FIT 时间戳"""
    epoch = datetime(1989, 12, 31, tzinfo=timezone.utc)
    return int((dt - epoch).total_seconds())

def deg_to_semicircles(deg):
    """将度数转换为 FIT 格式的半圆单位"""
    return int(deg * (2**31 / 180))

# --- 主转换函数 ---
def tcx_to_fit_binary(tcx_path, fit_path):
    try:
        tree = ET.parse(tcx_path)
        root = tree.getroot()
    except (ET.ParseError, FileNotFoundError) as e:
        print(f"错误：无法解析或找到TCX文件 '{tcx_path}'。原因: {e}")
        return

    ns = {'ns': get_namespace(root.tag)}
    activity = root.find('.//ns:Activity', ns)
    if activity is None:
        print("错误：在TCX文件中未找到 <Activity> 标签。")
        return
        
    lap_element = activity.find('ns:Lap', ns)
    if lap_element is None:
        print("错误：在TCX文件中未找到 <Lap> 标签。")
        return

    start_time_str = lap_element.get('StartTime')
    start_time = datetime.strptime(start_time_str, "%Y-%m-%dT%H:%M:%SZ").replace(tzinfo=timezone.utc)
    
    total_time_elem = lap_element.find('ns:TotalTimeSeconds', ns)
    total_time = float(total_time_elem.text) if total_time_elem is not None else 0.0
    
    distance_elem = lap_element.find('ns:DistanceMeters', ns)
    distance = float(distance_elem.text) if distance_elem is not None else 0.0
    
    max_speed_elem = lap_element.find('ns:MaximumSpeed', ns)
    max_speed = float(max_speed_elem.text) if max_speed_elem is not None else 0.0

    calories_elem = lap_element.find('ns:Calories', ns)
    calories = int(calories_elem.text) if calories_elem is not None else 0

    trackpoints = lap_element.findall('.//ns:Trackpoint', ns)

    # 准备消息记录数据
    message_records = bytearray()

    # --- FileId 消息 ---
    file_id_fields = [
        (FIELD_NUM_FILE_ID_TYPE, 1, BASE_TYPE_ENUM),
        (FIELD_NUM_FILE_ID_MANUFACTURER, 2, BASE_TYPE_UINT16),
        (FIELD_NUM_FILE_ID_PRODUCT, 2, BASE_TYPE_UINT16),
        (FIELD_NUM_FILE_ID_SERIAL_NUMBER, 4, BASE_TYPE_UINT32),
        (FIELD_NUM_FILE_ID_TIME_CREATED, 4, BASE_TYPE_UINT32),
    ]
    write_definition_message(message_records, local_msg_type=0, global_msg_num=MESG_NUM_FILE_ID, fields=file_id_fields)
    file_id_data = [
        struct.pack('<B', 4), struct.pack('<H', MANUFACTURER_GARMIN),
        struct.pack('<H', 0), struct.pack('<I', 12345),
        struct.pack('<I', datetime_to_fit_timestamp(datetime.now(timezone.utc))),
    ]
    write_data_message(message_records, local_msg_type=0, data=file_id_data)

    # --- Session 消息 ---
    session_fields = [
        (FIELD_NUM_SPORT, 1, BASE_TYPE_ENUM), (FIELD_NUM_START_TIME, 4, BASE_TYPE_UINT32),
        (FIELD_NUM_TOTAL_ELAPSED_TIME, 4, BASE_TYPE_FLOAT32), (FIELD_NUM_TOTAL_TIMER_TIME, 4, BASE_TYPE_FLOAT32),
        (FIELD_NUM_TOTAL_DISTANCE, 4, BASE_TYPE_FLOAT32), (FIELD_NUM_MAX_SPEED, 4, BASE_TYPE_FLOAT32),
        (FIELD_NUM_TOTAL_CALORIES, 2, BASE_TYPE_UINT16),
    ]
    write_definition_message(message_records, local_msg_type=1, global_msg_num=MESG_NUM_SESSION, fields=session_fields)
    session_data = [
        struct.pack('<B', SPORT_RUNNING), struct.pack('<I', datetime_to_fit_timestamp(start_time)),
        struct.pack('<f', total_time), struct.pack('<f', total_time),
        struct.pack('<f', distance), struct.pack('<f', max_speed), struct.pack('<H', calories),
    ]
    write_data_message(message_records, local_msg_type=1, data=session_data)

    # --- Lap 消息 ---
    write_definition_message(message_records, local_msg_type=2, global_msg_num=MESG_NUM_LAP, fields=session_fields)
    write_data_message(message_records, local_msg_type=2, data=session_data)

    # --- Record 消息 ---
    record_fields = [
        (FIELD_NUM_POSITION_LAT, 4, BASE_TYPE_SINT32), (FIELD_NUM_POSITION_LONG, 4, BASE_TYPE_SINT32),
        (FIELD_NUM_TIMESTAMP, 4, BASE_TYPE_UINT32), (FIELD_NUM_CADENCE, 1, BASE_TYPE_UINT8),
    ]
    write_definition_message(message_records, local_msg_type=3, global_msg_num=MESG_NUM_RECORD, fields=record_fields)
    
    for tp in trackpoints:
        time_elem = tp.find('ns:Time', ns)
        if time_elem is None: continue
        time_str = time_elem.text
        try:
            tp_time = datetime.strptime(time_str, "%Y-%m-%dT%H:%M:%S.%fZ").replace(tzinfo=timezone.utc)
        except ValueError:
            tp_time = datetime.strptime(time_str, "%Y-%m-%dT%H:%M:%SZ").replace(tzinfo=timezone.utc)

        pos = tp.find('ns:Position', ns)
        cadence = tp.find('ns:Cadence', ns)
        
        record_data = []
        if pos is not None:
            lat_deg_elem = pos.find('ns:LatitudeDegrees', ns)
            lon_deg_elem = pos.find('ns:LongitudeDegrees', ns)
            if lat_deg_elem is not None and lon_deg_elem is not None:
                lat = float(lat_deg_elem.text)
                lon = float(lon_deg_elem.text)
                record_data.append(struct.pack('<i', deg_to_semicircles(lat)))
                record_data.append(struct.pack('<i', deg_to_semicircles(lon)))
            else:
                record_data.append(struct.pack('<i', 0))
                record_data.append(struct.pack('<i', 0))
        else:
            record_data.append(struct.pack('<i', 0))
            record_data.append(struct.pack('<i', 0))

        record_data.append(struct.pack('<I', datetime_to_fit_timestamp(tp_time)))
        
        if cadence is not None:
            record_data.append(struct.pack('<B', int(cadence.text)))
        else:
            record_data.append(struct.pack('<B', 0))
            
        write_data_message(message_records, local_msg_type=3, data=record_data)

    # 写入文件
    with open(fit_path, 'wb') as f:
        data_size = len(message_records)
        header = struct.pack('<BHBIB', 14, 0, 0, data_size) + b'.FIT'
        header_crc = calculate_crc(header[:-2])
        full_header = header[:-2] + struct.pack('<H', header_crc)
        f.write(full_header)

        f.write(message_records)
        
        file_crc = calculate_crc(message_records)
        f.write(struct.pack('<H', file_crc))

    print(f"转换成功！二进制 FIT 文件已保存到: {fit_path}")


if __name__ == "__main__":
    input_tcx_file = fit_config.tcxpath+"/"+"cs.tcx"
    output_fit_file = fit_config.fitpath+"/"+"output_binary.fit"
    
    tcx_to_fit_binary(input_tcx_file, output_fit_file)
