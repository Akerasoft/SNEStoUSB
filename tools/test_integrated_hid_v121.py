#!/usr/bin/env python3
"""Compile actual candidate driver against host-only endpoint mocks; not AVR validation."""
from pathlib import Path
import shutil, tempfile, subprocess, os
root=Path(__file__).resolve().parents[1]
with tempfile.TemporaryDirectory() as d:
    p=Path(d); device=p/'Drivers/USB/Class/Device'; device.mkdir(parents=True)
    core=p/'Drivers/USB/Core'; core.mkdir(parents=True)
    (core/'USBMode.h').write_text('#define USB_CAN_BE_DEVICE\n')
    mock=root/'tools/hid-v119-host'
    shutil.copy2(mock/'HIDClassDevice.h', device/'HIDClassDevice.h')
    shutil.copy2(root/'design-candidates/integrated-v0.121/HIDClassDevice.c',device/'HIDClassDevice.c')
    cmd=[os.environ.get('CC','gcc'),'-std=c11','-O2','-Wall','-Wextra','-Werror','-Wvla','-I'+str(mock),'-I'+str(root/'firmware/src'),str(device/'HIDClassDevice.c'),str(mock/'test.c'),str(root/'firmware/src/gamepad.c'),'-o',str(p/'test')]
    subprocess.run(cmd,check=True)
    subprocess.run([str(p/'test')],check=True)
