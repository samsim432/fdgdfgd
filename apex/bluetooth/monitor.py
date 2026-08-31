import asyncio

from bleak import BleakClient, BleakScanner


NOTIFY_UUID = "0000ff02-0000-1000-8000-00805f9b34fb"


async def find_device(address: str):
    print(f"📡 Looking for {address}...")

    devices = await BleakScanner.discover(
        timeout=10,
        return_adv=True,
    )

    for device_address, (device, advertisement) in devices.items():
        if device_address.lower() == address.lower():
            return device

    return None


async def monitor(address: str, seconds: int = 20) -> None:
    device = await find_device(address)

    if device is None:
        print("❌ Device not found.")
        return

    print(f"✅ Found: {device.name or 'Unknown'}")
    print(f"🔗 Connecting...")

    try:
        async with BleakClient(device) as client:
            print(f"Connected: {client.is_connected}")

            def handle_notification(sender, data: bytearray):
                print(
                    "\n📨 Notification received"
                )
                print(f"   Characteristic: {sender}")
                print(f"   HEX: {data.hex(' ')}")
                print(f"   RAW: {bytes(data)!r}")

            print(
                f"\n👂 Subscribing to notifications..."
            )

            await client.start_notify(
                NOTIFY_UUID,
                handle_notification,
            )

            print(
                f"👂 Listening for {seconds} seconds..."
            )
            print(
                "Interact with the device if possible.\n"
            )

            await asyncio.sleep(seconds)

            await client.stop_notify(
                NOTIFY_UUID
            )

            print("\n✅ Monitoring complete.")

    except Exception as exc:
        print(f"\n❌ Bluetooth error: {exc}")


def monitor_device(
    address: str,
    seconds: int = 20,
) -> None:
    asyncio.run(
        monitor(address, seconds)
    )