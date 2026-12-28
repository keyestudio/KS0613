# lib/ble_uart.py
# Nordic UART Service (BLE) peripheral for MicroPython ESP32
from bluetooth import BLE, UUID, FLAG_NOTIFY, FLAG_WRITE

_UART_UUID_STR = "6E400001-B5A3-F393-E0A9-E50E24DCCA9E"
_UART_UUID_ADV = bytes([
    0x9E, 0xCA, 0xDC, 0x24, 0x0E, 0xE5, 0xA9, 0xE0,
    0x93, 0xF3, 0xA3, 0xB5, 0x01, 0x00, 0x40, 0x6E,
])
_UART_UUID = UUID(_UART_UUID_STR)
_UART_TX = (UUID("6E400003-B5A3-F393-E0A9-E50E24DCCA9E"), FLAG_NOTIFY)
_UART_RX = (UUID("6E400002-B5A3-F393-E0A9-E50E24DCCA9E"), FLAG_WRITE)
_UART_SERVICE = (_UART_UUID, (_UART_TX, _UART_RX))

def _uuid_bytes(value):
    if isinstance(value, str):
        raw = bytes.fromhex(value.replace("-", ""))
        out = bytearray()
        for i in range(len(raw) - 1, -1, -1):
            out.append(raw[i])
        return bytes(out)
    if isinstance(value, int):
        return bytes([value & 0xFF, (value >> 8) & 0xFF])
    return value

def _advertising_payload(services=(), name=None, flags=True):
    payload = bytearray()
    def add(adv_type, value):
        payload.extend(bytes([len(value) + 1, adv_type]) + value)
    if flags:
        add(0x01, bytes([0x02 | 0x04]))
    for value in services:
        raw = _uuid_bytes(value)
        if len(raw) == 2:
            add(0x03, raw)
        else:
            add(0x07, raw)
    if name:
        add(0x09, name.encode())
    return payload

class BLEUART:
    def __init__(self, name="ESP32_UART"):
        self._ble = BLE()
        self._ble.active(True)
        self._connections = set()
        self._callback = None
        self._disconnect_callback = None
        self._ble.irq(self._irq)
        ((self._tx, self._rx),) = self._ble.gatts_register_services((_UART_SERVICE,))
        self._adv_data = _advertising_payload(name=name)
        self._resp_data = _advertising_payload([_UART_UUID_ADV], flags=False)
        self._advertise()

    def _advertise(self):
        self._ble.gap_advertise(
            100000,
            adv_data=self._adv_data,
            resp_data=self._resp_data,
        )

    def _irq(self, event, data):
        # 1: central connect, 2: central disconnect, 3: GATTS write
        if event == 1:
            self._connections.add(data[0])
        elif event == 2:
            self._connections.discard(data[0])
            if not self._connections:
                self._advertise()
                if self._disconnect_callback:
                    self._disconnect_callback()
        elif event == 3 and self._callback and len(data) >= 2:
            self._callback(self._ble.gatts_read(data[1]))

    def connected(self):
        return len(self._connections) > 0

    def on_receive(self, callback):
        self._callback = callback

    def on_disconnect(self, callback):
        self._disconnect_callback = callback

    def send(self, data):
        if isinstance(data, str):
            data = data.encode()
        for conn in list(self._connections):
            try:
                self._ble.gatts_notify(conn, self._tx, data)
            except OSError:
                pass
