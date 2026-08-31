from apex.bluetooth.scanner import scan_devices


def main() -> None:
    print("🔵 Apex Bluetooth Test\n")

    devices = scan_devices(timeout=10)

    print(f"\n✅ Scan complete. Found {len(devices)} device(s).")


if __name__ == "__main__":
    main()