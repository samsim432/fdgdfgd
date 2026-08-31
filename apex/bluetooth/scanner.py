import asyncio

from bleak import BleakScanner


class BluetoothScanner:
    async def scan(self, timeout: float = 5.0) -> list:
        print(f"📡 Scanning for Bluetooth devices ({timeout:.1f}s)...")

        devices = await BleakScanner.discover(
            timeout=timeout,
            return_adv=True,
        )

        print(f"\nFound {len(devices)} device(s):\n")

        results = []

        for address, (device, advertisement) in devices.items():
            name = device.name or advertisement.local_name or "Unknown"
            rssi = advertisement.rssi

            print(
                f"• {name}"
                f" | {address}"
                f" | RSSI: {rssi}"
            )

            results.append(
                {
                    "name": name,
                    "address": address,
                    "rssi": rssi,
                    "device": device,
                    "advertisement": advertisement,
                }
            )

        return results


def scan_devices(timeout: float = 5.0) -> list:
    return asyncio.run(
        BluetoothScanner().scan(timeout)
    )