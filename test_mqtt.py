import os
import ssl
import paho.mqtt.client as mqtt
from dotenv import load_dotenv

load_dotenv()

PRINTER_IP = os.getenv("PRINTER_IP")
PRINTER_ACCESS_CODE = os.getenv("PRINTER_ACCESS_CODE")


def on_connect(client, userdata, flags, reason_code, properties):
    print("Conectado!")
    print("Reason code:", reason_code)

def on_message(client, userdata, msg):
    print(f"{msg.topic}: {msg.payload.decode(errors='ignore')}")

client = mqtt.Client(
    mqtt.CallbackAPIVersion.VERSION2
)

client.username_pw_set(
    username="bblp",
    password=PRINTER_ACCESS_CODE
)

client.tls_set(
    cert_reqs=ssl.CERT_NONE
)

client.tls_insecure_set(True)

client.on_connect = on_connect
client.on_message = on_message

client.connect(
    PRINTER_IP,
    8883,
    60
)

client.loop_forever()