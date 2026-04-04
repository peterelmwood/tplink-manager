from tplinkrouterc6u import TPLinkDecoClient
from logging import Logger
import getpass


def main():
    password = getpass.getpass("Enter your Deco app / owner account password: ")
    client = TPLinkDecoClient(
        'http://192.168.68.1',      # Your primary Deco's IP (or http://tplinkdeco.net)
        password,                   # Your Deco app / owner account password
        logger=Logger('deco')
    )

    client.authorize()
    status = client.get_status()

    for device in status.devices:
        print(f"{device.hostname} — {device.ipaddr} — {device.macaddr}")


if __name__ == "__main__":
    main()
