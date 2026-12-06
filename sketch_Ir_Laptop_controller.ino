#include <IRremote.hpp>

#define IR_RECEIVE_PIN 2

void setup() {
  Serial.begin(9600);

  IrReceiver.begin(IR_RECEIVE_PIN, ENABLE_LED_FEEDBACK);

  Serial.println("IR Remote is Ready!");
  Serial.println("Press any button on your remote.");
}

void loop() {
  if (IrReceiver.decode()) {

    Serial.print("Address: ");
    Serial.println(IrReceiver.decodedIRData.address, HEX);

    Serial.print("Command: ");
    Serial.println(IrReceiver.decodedIRData.command, HEX);

    Serial.println("----------------");

    IrReceiver.resume();
  }
}