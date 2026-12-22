#include <Servo.h>
#include "LiquidCrystal_I2C.h"

Servo servo;
LiquidCrystal_I2C lcd(0x27, 20, 4);

int eskiAci = -1;

void setup() {
  Serial.begin(9600);
  delay(100);
  Serial.println("Program basladi");

  analogReadResolution(10);
  servo.attach(D9);

  lcd.init();
  lcd.backlight();
  lcd.print("Servo Kontrol");
}

void loop() {
  int deger = analogRead(A0);
  int aci = map(deger, 0, 1023, 0, 180);

  if (aci != eskiAci) {
    servo.write(aci);

    lcd.setCursor(0, 1);
    lcd.print("Aci: ");
    lcd.print(aci);
    lcd.write(223);
    lcd.print("   ");

    eskiAci = aci;
  }

  delay(20);
}
