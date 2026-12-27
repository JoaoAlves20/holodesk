// Teste da luva: mostra no Monitor Serial (115200) os dedos e a rotação da mão.
// Arduino IDE: placa "ESP32C3 Dev Module" e "USB CDC On Boot: Enabled".
#include <Wire.h>

const int SDA_PIN = 6, SCL_PIN = 7, MOTOR = 10;
const int DEDOS[3] = {4, 3, 1};  // indicador, médio, anelar
const char *NOMES[3] = {"INDICADOR", "MEDIO", "ANELAR"};
const uint8_t MPU = 0x68;

bool sensorOk = false;
bool antes[3] = {false, false, false};
unsigned long desligaMotor = 0, ultimoPrint = 0;

bool acordaSensor() {
  Wire.beginTransmission(MPU);
  Wire.write(0x6B);  // registrador de energia
  Wire.write(0);     // 0 = acordado
  return Wire.endTransmission() == 0;
}

int16_t le16() {
  int alto = Wire.read();
  int baixo = Wire.read();
  return (int16_t)((alto << 8) | baixo);
}

void setup() {
  Serial.begin(115200);
  for (int i = 0; i < 3; i++) pinMode(DEDOS[i], INPUT_PULLUP);
  pinMode(MOTOR, OUTPUT);
  digitalWrite(MOTOR, LOW);
  Wire.begin(SDA_PIN, SCL_PIN);
}

void loop() {
  unsigned long agora = millis();

  for (int i = 0; i < 3; i++) {
    bool tocando = digitalRead(DEDOS[i]) == LOW;  // encostou no polegar (GND)
    if (tocando && !antes[i]) {
      Serial.printf(">>> %s encostou no polegar\n", NOMES[i]);
      digitalWrite(MOTOR, HIGH);
      desligaMotor = agora + 60;
    }
    antes[i] = tocando;
  }
  if (desligaMotor && (long)(agora - desligaMotor) >= 0) {
    digitalWrite(MOTOR, LOW);
    desligaMotor = 0;
  }

  if (agora - ultimoPrint >= 200) {
    ultimoPrint = agora;
    if (!sensorOk) sensorOk = acordaSensor();
    Wire.beginTransmission(MPU);
    Wire.write(0x3B);
    if (!sensorOk || Wire.endTransmission(false) != 0 || Wire.requestFrom((int)MPU, 14) != 14) {
      sensorOk = false;
      Serial.println("sensor NAO encontrado: confira VCC, GND, SDA (6) e SCL (7)");
    } else {
      float ax = le16() / 16384.0, ay = le16() / 16384.0, az = le16() / 16384.0;
      le16();  // temperatura
      float gx = le16() / 131.0, gy = le16() / 131.0, gz = le16() / 131.0;
      Serial.printf("inclinacao %.2f %.2f %.2f | giro %.0f %.0f %.0f\n", ax, ay, az, gx, gy, gz);
    }
  }
  delay(5);
}
