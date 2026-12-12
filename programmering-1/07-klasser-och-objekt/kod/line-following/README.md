# Line following

Programmet till [Miniprojekt 3.1](../../miniprojekt-3-1.md). Det får en LEGO Mindstorms EV3-robot att följa en svart linje med en PID-regulator.

## Kör programmet

1. Bygg en robot med motorerna i port B och C och färgsensorn i port 1, riktad mot underlaget.
2. Följ ⭐ [Java på EV3 med ev3dev](../../../../extra/java/ev3dev.md) med `LineFollowingEV3.java` och `Ev3.java`. Kör utan kabel på en fri yta.
3. Placera sensorn över vitt och tryck på mittknappen. Släpp knappen och upprepa över svart. Kontrollera att värdena skiljer sig åt.
4. Ställ sensorn över linjens kant. Tryck på mittknappen och släpp den för att starta. Tryck på mittknappen och släpp den igen för att stoppa. Bakåtknappen avbryter direkt. Om roboten svänger bort från linjen provar du den andra kanten.
