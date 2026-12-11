import json
import argparse
import asyncio
import logging

from ..base_devices import BaseDeviceV1, BaseDeviceV2
from ..fields import FieldName, get_unit
from ..utils.device_builder import build_device
from .types import ReadallData


async def async_parse_file(filename: str):
    print(f"Reading file {filename}")

    with open(filename, "r") as json_data:
        dict_data = json.load(json_data)
        data = ReadallData(**dict_data)

    if data.iotVersion == 1:
        device = BaseDeviceV1()
    else:
        device = BaseDeviceV2()

    registers_map = bytearray(40000)

    for reg_addr, hex_str in data.registers.items():
        if len(hex_str) > 0:
            byte_offset = int(reg_addr) * 2
            raw_bytes = bytes.fromhex(hex_str)
            registers_map[byte_offset : byte_offset + len(raw_bytes)] = raw_bytes

    # Pass 0 (not 1) because registers_map[0] is register 0
    parsed = device.parse(0, registers_map, 0)

    device_type = parsed.get(FieldName.DEVICE_TYPE.value)

    if device_type is None:
        print("Unknown device type")
        print("Parsed data:", parsed)
        return

    device = build_device(device_type + "12345678")

    data = device.parse(0, registers_map, 0)

    print()
    for key, value in data.items():
        key = FieldName(key)
        unit = get_unit(key)
        print(f"{key}: {value}" + ("" if unit is None else unit))


def start():
    """Entrypoint."""
    parser = argparse.ArgumentParser(description="Parse readall output files")
    parser.add_argument(
        "file", type=str, help="JSON file of the powerstation readall output"
    )
    args = parser.parse_args()

    if args.file is None:
        parser.print_help()
        return

    logging.basicConfig(level=logging.WARNING)

    asyncio.run(async_parse_file(args.file))
