/*
 * File name: Passive Buzzer
 * Function: Passive buzzer plays a melody
 * Compiling IDE: Arduino IDE
 * Author: https://www.keyestudio.com/
 */

const int buzzerPin = 8; // Passive buzzer signal pin connected to pin 8

int melody[] = {262, 294, 330, 349, 392, 440, 494, 523}; // Do Re Mi Fa Sol La Si Do
int noteDuration = 400; // Each note lasts 400 ms

void setup() {
  Serial.begin(115200);        // Open serial port at 115200 bps
  pinMode(buzzerPin, OUTPUT);  // Set the signal pin as output
  Serial.println("Passive Buzzer Ready");
}

void loop() {
  for (int i = 0; i < 8; i++) {
    Serial.print("Note ");
    Serial.print(i + 1);
    Serial.print(": ");
    Serial.print(melody[i]);
    Serial.println(" Hz");
    tone(buzzerPin, melody[i], noteDuration); // Play a sound at the corresponding frequency
    delay(noteDuration + 80); // Wait for the note to finish, then a short gap
  }

  noTone(buzzerPin); // Turn off the sound
  Serial.println("Pause 1s");
  delay(1000); // Pause 1 second before repeating
}
