"""
File: signal_interface_helpers.py
Description: Helper module for signal definitions
Author: Richard Löfwenberg
Created: 2026-11-19
"""

class CanSignal:
    def __init__(self, database_signal, is_input: bool):
        self.name = database_signal.name
        self.size = database_signal.size
        self.signed = database_signal.signed
        self.transmitter = database_signal.message.transmitter
        self.receivers = database_signal.receivers
        self.database_signal = database_signal
        self.is_input = is_input
        self.is_consumed = False

    @property
    def type(self):
        if self.size == 1:
            return "bool"
        elif self.size <= 8:
            if self.signed:
                return "int8_t"
            else:
                return "uint8_t"
        elif self.size <= 16:
            if self.signed:
                return "int16_t"
            else:
                return "uint16_t"
        else:
            if self.signed:
                return "int32_t"
            else:
                return "uint32_t"


class IOSignal:
    def __init__(self, signal_name: str, connection: str, is_input: bool, pullup: bool, default_value: bool):
        self.name = signal_name
        self.connection = connection
        self.is_input = is_input
        self.pullup = pullup
        self.default_value = default_value
        self.type = "bool"

    @classmethod
    def parse_signals(cls, json_signal_list: list[dict]) -> dict[str,IOSignal]:
        signals = {}
        for i, signal_dict in enumerate(json_signal_list):
            if "name" not in signal_dict:
                raise ValueError(f"Expecting name entry for IO signal number {i + 1}")

            signal_name = signal_dict["name"]

            if signal_name in signals:
                raise ValueError(f"Duplicate entry for IO signal {signal_name}")

            if "input" not in signal_dict:
                raise ValueError(f"Expecting input entry for IO signal {signal_name}")

            is_input = signal_dict["input"]

            if not isinstance(is_input, bool):
                raise ValueError(f"Expecting boolean value for input entry in IO signal {signal_name}")

            if "connection" not in signal_dict:
                raise ValueError(f"Expecting connection entry for IO signal {signal_name}")

            pin_connection = signal_dict["connection"]

            if "pullup" not in signal_dict:
                raise ValueError(f"Expecting pullup entry for IO signal {signal_name}")

            pullup = signal_dict["pullup"]

            if not isinstance(pullup, bool):
                raise ValueError(f"Expecting boolean value for pullup entry in IO signal {signal_name}")

            if "default" not in signal_dict:
                raise ValueError(f"Expecting default value for IO signal {signal_name}")

            default_value = signal_dict["default"]

            if not isinstance(default_value, bool):
                raise ValueError(f"Expecting boolean value for default value entry in IO signal {signal_name}")

            signal = cls(signal_name, pin_connection, is_input, pullup, default_value)

            signals[signal_name] = signal

        return signals


class InternalSignal:
    def __init__(self, signal_name: str, signal_type: str, default_value):
        self.name = signal_name
        self.type = signal_type
        self.default_value = default_value

    @classmethod
    def parse_signals(cls, json_signal_list: list[dict]) -> dict[str, InternalSignal]:
        signals = {}
        for i, signal_dict in enumerate(json_signal_list):
            if "name" not in signal_dict:
                raise ValueError(f"Expecting name entry for {cls.__name__} number {i + 1}")

            signal_name = signal_dict["name"]

            if signal_name in signals:
                raise ValueError(f"Duplicate entry for {cls.__name__} {signal_name}")

            if "type" not in signal_dict:
                raise ValueError(f"Expecting type entry for {cls.__name__} {signal_name}")

            signal_type = signal_dict["type"]

            if "default" not in signal_dict:
                # If not default value found, set 0
                default_value = 0
            else:
                default_value = signal_dict["default"]

            signal = cls(signal_name, signal_type, default_value)

            signals[signal_name] = signal

        return signals

class MCUConfiguration:
    def __init__(self, mcu_name: str):
        self.mcu_name = mcu_name

        self._pin_dict: dict[str, MCUConfiguration.SinglePin] = dict()
        if mcu_name in ["PIC18F27Q84", "PIC18F47Q84", "PIC18F57Q84"]:
            self._pin_dict["A0"] = self.SinglePin("A0")
            self._pin_dict["A1"] = self.SinglePin("A1")
            self._pin_dict["A2"] = self.SinglePin("A2")
            self._pin_dict["A3"] = self.SinglePin("A3")
            self._pin_dict["A4"] = self.SinglePin("A4")
            self._pin_dict["A5"] = self.SinglePin("A5")
            self._pin_dict["A6"] = self.SinglePin("A6")
            self._pin_dict["A7"] = self.SinglePin("A7")

            self._pin_dict["B0"] = self.SinglePin("B0")
            self._pin_dict["B1"] = self.SinglePin("B1")
            self._pin_dict["B2"] = self.SinglePin("B2")
            self._pin_dict["B3"] = self.SinglePin("B3")
            self._pin_dict["B4"] = self.SinglePin("B4")
            self._pin_dict["B5"] = self.SinglePin("B5")
            self._pin_dict["B6"] = self.SinglePin("B6")
            self._pin_dict["B7"] = self.SinglePin("B7")

            self._pin_dict["C0"] = self.SinglePin("C0")
            self._pin_dict["C1"] = self.SinglePin("C1")
            self._pin_dict["C2"] = self.SinglePin("C2")
            self._pin_dict["C3"] = self.SinglePin("C3")
            self._pin_dict["C4"] = self.SinglePin("C4")
            self._pin_dict["C5"] = self.SinglePin("C5")
            self._pin_dict["C6"] = self.SinglePin("C6")
            self._pin_dict["C7"] = self.SinglePin("C7")

            # RE3 disabled as it is MCLR. Uncomment if pin needs to be used as input
            # self._pin_dict["RE3"] = self.SinglePin("RE3")

            if mcu_name in ["PIC18F47Q84", "PIC18F57Q84"]:
                self._pin_dict["D0"] = self.SinglePin("D0")
                self._pin_dict["D1"] = self.SinglePin("D1")
                self._pin_dict["D2"] = self.SinglePin("D2")
                self._pin_dict["D3"] = self.SinglePin("D3")
                self._pin_dict["D4"] = self.SinglePin("D4")
                self._pin_dict["D5"] = self.SinglePin("D5")
                self._pin_dict["D6"] = self.SinglePin("D6")
                self._pin_dict["D7"] = self.SinglePin("D7")

                self._pin_dict["E0"] = self.SinglePin("E0")
                self._pin_dict["E1"] = self.SinglePin("E1")
                self._pin_dict["E2"] = self.SinglePin("E2")

            if mcu_name == "PIC18F47Q84":
                self._pin_dict["F0"] = self.SinglePin("F0")
                self._pin_dict["F1"] = self.SinglePin("F1")
                self._pin_dict["F2"] = self.SinglePin("F2")
                self._pin_dict["F3"] = self.SinglePin("F3")
                self._pin_dict["F4"] = self.SinglePin("F4")
                self._pin_dict["F5"] = self.SinglePin("F5")
                self._pin_dict["F6"] = self.SinglePin("F6")
                self._pin_dict["F7"] = self.SinglePin("F7")

        else:
            raise ValueError(f"ECU model {mcu_name} not supported!")

    def __getitem__(self, item: str) -> IOSignal | str:
        return self._pin_dict[item].allocation

    def __setitem__(self, item: str, value: IOSignal | str):
        if not item in self._pin_dict:
            raise ValueError(f"MCU model {self.mcu_name} does not support pin {item}!")

        self._pin_dict[item].allocation = value

    def __contains__(self, item):
        return item in self._pin_dict

    @property
    def pins(self):
        return self._pin_dict

    @staticmethod
    def pin2pps(pin_name: str):
        # Convert A -> 0, B -> 1 etc.
        port = ord(pin_name[0]) - 65 # ord("A") == 65
        pin = int(pin_name[1])
        return port << 3 | pin


    class SinglePin:
        def __init__(self, pin_name: str):
            self.pin_name = pin_name
            self.allocation = None