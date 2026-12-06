"""Known SNEStoUSB root-sheet net aliases, compatible with historical boards."""
ROOT_NETS = frozenset(('5V', 'AVCC_FILTERED', 'CC1', 'CC2', 'GND', 'HWB', 'MCU_DM', 'MCU_DP', 'MISO', 'MOSI', 'RESET', 'SCK', 'SNES_CLK', 'SNES_DATA', 'SNES_LATCH', 'UCAP', 'USB_DM', 'USB_DP', 'XTAL1', 'XTAL2'))

def canonical_net(name):
    if isinstance(name, str) and name.startswith('/') and name[1:] in ROOT_NETS:
        return name[1:]
    return name

def net_names(root):
    raw = {n[1]: n[2] for n in root if isinstance(n, list) and len(n)>=3 and n[0]=='net'}
    result = {i: canonical_net(n) for i,n in raw.items()}
    if len(set(result.values())) != len(result):
        raise ValueError('Ambiguous canonical net names; refusing to merge distinct electrical nets')
    return result
