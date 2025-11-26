from pyscript import display

weather_today = {
    'location' : 'Quezon City',
    'temperature_c' : 29,
    'humidity' : 78,
    'condition' : 'Cloudy'
}
weather_today['condition'] = 'Sunny and Humid'
weather_today['heat_index_tomorrow'] = 40

display(weather_today, target='output')
display(temparature_c := weather_today['temperature_c'], target='output')

