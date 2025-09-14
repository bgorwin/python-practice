leaves = 19
daily_weather = ['☀️', '🌧️', '☁️']

for day in daily_weather:
    light = 1
    water = 1

    if day == '☀️':
        light = 2

    if day == '🌧️':
        water = 3

leaves += water + light
print("Leaves:", leaves)