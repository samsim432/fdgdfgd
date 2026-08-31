import asyncio

from bleak import BleakClient, BleakScanner


async def inspect_device(address: str) -> None:
    print(f"🔗 Connecting to {address}...")

    async with BleakClient(address) as client:
        print(f"Connected: {client.is_connected}\n")

        services = client.services

        for service in services:
            print(f"🔵 Service: {service.uuid}")
            print(f"   Description: {service.description}")

            for characteristic in service.characteristics:
                print(f"   🟢 Characteristic: {characteristic.uuid}")
                print(f"      Description: {characteristic.description}")
                print(
                    f"      Properties: "
                    f"{', '.join(characteristic.properties)}"
                )

        print("\n✅ Inspection complete.")


async def find_and_inspect(name: str) -> None:
    print(f"📡 Searching for: {name}")

    devices = await BleakScanner.discover(
        timeout=10,
        return_adv=True,
    )

    matches = []

    for address, (device, advertisement) in devices.items():
        device_name = (
            device.name
            or advertisement.local_name
            or "Unknown"
        )

        if name.lower() in device_name.lower():
            matches.append((address, device_name))

    if not matches:
        print(f"❌ Could not find: {name}")
        return

    print("\nFound:")

    for address, device_name in matches:
        print(f"• {device_name} | {address}")

    address, device_name = matches[0]

    print(f"\n🔎 Inspecting {device_name}...")
    await inspect_device(address)


def inspect(name: str) -> None:
    asyncio.run(find_and_inspect(name))