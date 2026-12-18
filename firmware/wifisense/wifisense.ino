// wifisense.ino — ESP32-S3 sensor node. BUILD IT IN STAGES, flash and test each one.
//
// STAGE 1  Blink the LED (pin 2 through a 220 ohm resistor). Proves the toolchain works.
// STAGE 2  Scan Wi-Fi and print each network's SSID, RSSI and channel to Serial.
//          Example sketch: File > Examples > WiFi > WiFiScan
// STAGE 3  OLED: print "Hello" on the SSD1306 (I2C, SDA = GPIO 8, SCL = GPIO 9, address 0x3C).
//          Libraries: Adafruit SSD1306 + Adafruit GFX. Remember Wire.begin(8, 9).
// STAGE 4  Show the strongest network and its RSSI on the OLED.
// STAGE 5  Connect to your home Wi-Fi (settings in config.h, never in this file).
// STAGE 6  Build JSON {"device": ..., "networks": [{ssid, rssi, channel}, ...]}
//          (library: ArduinoJson) and POST it to receiver.py with HTTPClient.
// STAGE 7  Read the "summary" from the reply and show it on the OLED.
// STAGE 8  LED as a status light: solid = connected, blink = sending, fast blink = error.
//
// QUESTIONS
// - WiFi.scanNetworks() takes ~2 s and blocks. Does that matter here?
// - What happens to your loop if the ThinkPad is off? Add a timeout.

#include "config.h"

void setup() {
  // TODO
}

void loop() {
  // TODO
}
