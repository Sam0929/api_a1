import os
import ssl
import json
import paho.mqtt.client as mqtt
from dotenv import load_dotenv

load_dotenv()

PRINTER_IP = os.getenv("PRINTER_IP")
PRINTER_SERIAL = os.getenv("PRINTER_SERIAL")
PRINTER_ACCESS_CODE = os.getenv("PRINTER_ACCESS_CODE")

if not all([PRINTER_IP, PRINTER_SERIAL, PRINTER_ACCESS_CODE]):
    raise RuntimeError("Variáveis do .env não configuradas corretamente")

REPORT_TOPIC = f"device/{PRINTER_SERIAL}/report"
REQUEST_TOPIC = f"device/{PRINTER_SERIAL}/request"


def on_connect(client, userdata, flags, reason_code, properties):
    print("Conectado!")
    print("Reason code:", reason_code)

    client.subscribe(REPORT_TOPIC)
    print("Inscrito em:", REPORT_TOPIC)

    payload = {
        "pushing": {
            "sequence_id": "0",
            "command": "pushall"
        }
    }

    result = client.publish(
        REQUEST_TOPIC,
        json.dumps(payload)
    )

    print("pushall enviado:", result.rc)


def on_message(client, userdata, msg):
    print(f"\nTOPIC: {msg.topic}")
    print(f"PAYLOAD: {msg.payload.decode(errors='ignore')}")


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

print(f"Conectando em {PRINTER_IP}:8883...")
client.connect(PRINTER_IP, 8883, 60)

client.loop_forever()