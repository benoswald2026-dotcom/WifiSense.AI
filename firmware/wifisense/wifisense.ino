// WiFiSense AI - ESP32-S3 sensor node
// Scans nearby Wi-Fi networks, sends RSSI to receiver.py, shows the AI summary on the OLED.
// Libraries: Adafruit SSD1306, Adafruit GFX, ArduinoJson.  OLED: SDA=GPIO8, SCL=GPIO9.

#include <WiFi.h>
#include <HTTPClient.h>
#include <Wire.h>
#include <Adafruit_GFX.h>
#include <Adafruit_SSD1306.h>
#include <ArduinoJson.h>
#include "config.h"

Adafruit_SSD1306 display(128, 64, &Wire, -1);
const int LED_PIN = 2;  // status LED through a 220 ohm resistor
String summary = "starting...";

void show(const String& line1, const String& line2) {
  display.clearDisplay();
  display.setTextSize(1);
  display.setTextColor(SSD1306_WHITE);
  display.setCursor(0, 0);
  display.println(line1);
  display.setCursor(0, 16);
  display.println(line2);
  display.display();
}

void setup() {
  Serial.begin(115200);
  pinMode(LED_PIN, OUTPUT);
  Wire.begin(8, 9);
  display.begin(SSD1306_SWITCHCAPVCC, 0x3C);
  show("WiFiSense AI", "connecting...");

  WiFi.mode(WIFI_STA);
  WiFi.begin(WIFI_SSID, WIFI_PASSWORD);
  while (WiFi.status() != WL_CONNECTED) { delay(500); Serial.print("."); }
  digitalWrite(LED_PIN, HIGH);  // solid = connected
  Serial.println("\nConnected: " + WiFi.localIP().toString());
}

void loop() {
  int n = WiFi.scanNetworks();
  JsonDocument doc;
  doc["device"] = DEVICE_NAME;
  JsonArray nets = doc["networks"].to<JsonArray>();
  for (int i = 0; i < n && i < 15; i++) {
    JsonObject net = nets.add<JsonObject>();
    net["ssid"] = WiFi.SSID(i);
    net["rssi"] = WiFi.RSSI(i);
    net["channel"] = WiFi.channel(i);
  }
  WiFi.scanDelete();

  String body;
  serializeJson(doc, body);

  HTTPClient http;
  http.begin(RECEIVER_URL);
  http.addHeader("Content-Type", "application/json");
  digitalWrite(LED_PIN, LOW);  // blink off while sending
  int code = http.POST(body);
  if (code == 200) {
    JsonDocument reply;
    if (!deserializeJson(reply, http.getString())) summary = reply["summary"].as<String>();
  } else {
    summary = "receiver offline";
  }
  http.end();
  digitalWrite(LED_PIN, HIGH);

  String strongest = n > 0 ? WiFi.SSID(0) + " " + String(WiFi.RSSI(0)) + "dBm" : "no networks";
  show(strongest, summary);
  delay(SCAN_INTERVAL_MS);
}
